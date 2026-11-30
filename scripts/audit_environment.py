"""Collect a partial-safe environment report without changing the environment."""

from __future__ import annotations

import argparse
import importlib
import importlib.util
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from verify_upstream import VerificationError, verify_upstream

PROJECT_ROOT = Path(__file__).resolve().parents[1]
UPSTREAM_PATH = PROJECT_ROOT / "third_party" / "PromptAD"
REPORT_PATH = PROJECT_ROOT / "reports" / "phase_00" / "environment_audit.json"
# Required modules serve current reproduction entry points. Optional modules
# serve export or additional packages in the historical installer.
PACKAGES = {
    "numpy": ("numpy", True), "opencv": ("cv2", True),
    "torch": ("torch", True), "torchvision": ("torchvision", True),
    "timm": ("timm", True), "scikit_learn": ("sklearn", True),
    "scikit_image": ("skimage", True), "pandas": ("pandas", True),
    "scipy": ("scipy", True), "loguru": ("loguru", True),
    "tqdm": ("tqdm", True), "pillow": ("PIL", True),
    "ftfy": ("ftfy", True), "regex": ("regex", True),
    "onnx": ("onnx", False), "onnxruntime": ("onnxruntime", False),
    "torchaudio": ("torchaudio", False), "diffusers": ("diffusers", False),
    "transformers": ("transformers", False), "open_clip_torch": ("open_clip", False),
    "huggingface_hub": ("huggingface_hub", True),
    "accelerate": ("accelerate", False), "protobuf": ("google.protobuf", False),
}


def collect_python_info() -> dict:
    return {"version": sys.version, "executable": sys.executable,
            "prefix": sys.prefix, "implementation": platform.python_implementation()}


def collect_platform_info() -> dict:
    return {"system": platform.system(), "release": platform.release(),
            "machine": platform.machine(), "platform": platform.platform()}


def collect_cpu_info() -> dict:
    model = platform.processor() or None
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                model = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    return {"model": model, "logical_cpu_count": os.cpu_count()}


def inspect_package(name: str, module: str, *, required: bool) -> dict:
    """Distinguish missing packages from broken installed imports."""
    try:
        if importlib.util.find_spec(module.split(".")[0]) is None:
            return {"status": "error" if required else "unavailable",
                    "required": required, "error": f"{name} is not installed"}
        loaded = importlib.import_module(module)
        return {"status": "ok", "required": required,
                "version": getattr(loaded, "__version__", None)}
    except Exception as error:
        return {"status": "error", "required": required,
                "error": f"{type(error).__name__}: {error}"}


def collect_package_info() -> dict:
    return {name: inspect_package(name, module, required=required)
            for name, (module, required) in PACKAGES.items()}


def collect_torch_info() -> dict:
    try:
        torch = importlib.import_module("torch")
        available = torch.cuda.is_available()
        return {"status": "ok", "torch_version": torch.__version__,
                "cuda_runtime": torch.version.cuda, "cuda_available": available,
                "gpu_count": torch.cuda.device_count(),
                "gpus": [torch.cuda.get_device_name(i)
                         for i in range(torch.cuda.device_count())] if available else []}
    except Exception as error:
        return {"status": "error", "error": f"{type(error).__name__}: {error}"}


def run_command(command: list[str], cwd: Path | None = None) -> dict:
    environment = os.environ.copy()
    if command[0] == "git":
        environment = {key: value for key, value in environment.items()
                       if not key.startswith("GIT_")}
        environment.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    try:
        result = subprocess.run(command, cwd=cwd, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", check=False,
                                timeout=15, env=environment)
        return {"status": "ok" if result.returncode == 0 else "error",
                "returncode": result.returncode,
                "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}
    except FileNotFoundError as error:
        return {"status": "unavailable", "returncode": None, "stdout": "", "stderr": str(error)}
    except (OSError, subprocess.TimeoutExpired) as error:
        return {"status": "error", "returncode": None, "stdout": "", "stderr": str(error)}


def collect_nvidia_info() -> dict:
    result = run_command(["nvidia-smi"])
    driver = re.search(r"Driver Version:\s*([0-9.]+)", result["stdout"])
    cuda = re.search(r"CUDA Version:\s*([0-9.]+)", result["stdout"])
    return {**result, "available": result["returncode"] == 0,
            "driver_version": driver.group(1) if driver else None,
            "reported_cuda_version": cuda.group(1) if cuda else None}


def collect_git_info() -> dict:
    info = {"status": "ok", "errors": []}
    for label, path in (("project", PROJECT_ROOT), ("upstream", UPSTREAM_PATH)):
        sha = run_command(["git", "--no-optional-locks", "rev-parse", "HEAD"], cwd=path)
        state = run_command(["git", "--no-optional-locks", "status",
                             "--porcelain", "--untracked-files=all"], cwd=path)
        info[f"{label}_sha"] = sha["stdout"] if sha["returncode"] == 0 else None
        info[f"{label}_dirty"] = bool(state["stdout"]) if state["returncode"] == 0 else None
        if sha["returncode"] != 0 or state["returncode"] != 0:
            info["status"] = "error"
            info["errors"].append({"repository": label, "sha": sha, "working_tree": state})
    try:
        verify_upstream(PROJECT_ROOT)
    except VerificationError as error:
        info["status"] = "error"
        info["errors"].append(str(error))
    return info


def build_audit() -> dict:
    audit = {"schema_version": 2, "captured_at": datetime.now(timezone.utc).isoformat(),
             "platform": collect_platform_info(), "python": collect_python_info(),
             "cpu": collect_cpu_info(), "torch_cuda": collect_torch_info(),
             "nvidia": collect_nvidia_info(), "packages": collect_package_info(),
             "git": collect_git_info(),
             "tools": {name: shutil.which(name) for name in
                       ("git", "gcc", "g++", "cmake", "ctest", "ninja")}}
    observations = [audit["git"], audit["torch_cuda"], *audit["packages"].values()]
    audit["status"] = "error" if any(o["status"] == "error" for o in observations) else "ok"
    return audit


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    parser.add_argument("--output", type=Path,
                        default=REPORT_PATH.with_name(f"environment_audit_{stamp}.json"))
    args = parser.parse_args(argv)
    audit = build_audit()
    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as file:
            json.dump(audit, file, indent=2)
            file.write("\n")
    except OSError as error:
        print(f"Cannot write audit: {error}", file=sys.stderr)
        return 1
    print(f"Environment audit written to {args.output} ({audit['status']})")
    return int(audit["status"] != "ok")


if __name__ == "__main__":
    raise SystemExit(main())
