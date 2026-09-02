import json
import os
import platform
import re
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import cv2
import numpy
import onnx
import onnxruntime
import torch


PROJECT_ROOT = Path(__file__).resolve().parents[1]
UPSTREAM_PATH = PROJECT_ROOT / "third_party" / "PromptAD"
REPORT_PATH = PROJECT_ROOT / "reports" / "phase_00" / "environment_audit.json"


def collect_python_info():
    return {
        "version": sys.version,
        "executable": sys.executable,
        "prefix": sys.prefix,
        "implementation": platform.python_implementation(),
    }


def collect_platform_info():
    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "platform": platform.platform(),
    }


def collect_cpu_info():
    cpu_model = None

    try:
        with open("/proc/cpuinfo", encoding="utf-8") as file:
            for line in file:
                if line.startswith("model name"):
                    cpu_model = line.split(":", 1)[1].strip()
                    break
    except OSError:
        pass

    return {
        "model": cpu_model,
        "logical_cpu_count": os.cpu_count(),
    }


def collect_torch_info():
    cuda_available = torch.cuda.is_available()

    return {
        "torch_version": torch.__version__,
        "cuda_runtime": torch.version.cuda,
        "cuda_available": cuda_available,
        "gpu_count": torch.cuda.device_count(),
        "gpus": [
            torch.cuda.get_device_name(index)
            for index in range(torch.cuda.device_count())
        ] if cuda_available else [],
    }


def run_command(command, cwd=None):
    result = subprocess.run(
        command,
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )

    return {
        "returncode": result.returncode,
        "stdout": result.stdout.strip(),
        "stderr": result.stderr.strip(),
    }


def collect_nvidia_info():
    result = run_command(["nvidia-smi"])

    if result["returncode"] != 0:
        return {
            "available": False,
            "driver_version": None,
            "reported_cuda_version": None,
        }

    output = result["stdout"]

    driver_match = re.search(r"Driver Version:\s*([0-9.]+)", output)
    cuda_match = re.search(r"CUDA Version:\s*([0-9.]+)", output)

    return {
        "available": True,
        "driver_version": driver_match.group(1) if driver_match else None,
        "reported_cuda_version": cuda_match.group(1) if cuda_match else None,
    }


def collect_package_info():
    return {
        "numpy": numpy.__version__,
        "opencv": cv2.__version__,
        "onnx": onnx.__version__,
        "onnxruntime": onnxruntime.__version__,
        "onnxruntime_providers": onnxruntime.get_available_providers(),
        "torch": torch.__version__,
        "torchvision": version("torchvision"),
        "torchaudio": version("torchaudio"),
        "diffusers": version("diffusers"),
        "transformers": version("transformers"),
        "timm": version("timm"),
        "open_clip_torch": version("open-clip-torch"),
        "huggingface_hub": version("huggingface-hub"),
        "accelerate": version("accelerate"),
        "scikit_learn": version("scikit-learn"),
        "scikit_image": version("scikit-image"),
        "pandas": version("pandas"),
        "scipy": version("scipy"),
        "protobuf": version("protobuf"),
    }


def collect_git_info():
    project_sha = run_command(
        ["git", "rev-parse", "HEAD"],
        cwd=PROJECT_ROOT,
    )

    project_status = run_command(
        ["git", "status", "--porcelain"],
        cwd=PROJECT_ROOT,
    )

    upstream_sha = run_command(
        ["git", "rev-parse", "HEAD"],
        cwd=UPSTREAM_PATH,
    )

    upstream_status = run_command(
        ["git", "status", "--porcelain"],
        cwd=UPSTREAM_PATH,
    )

    return {
        "project_sha": project_sha["stdout"],
        "project_dirty": bool(project_status["stdout"]),
        "upstream_sha": upstream_sha["stdout"],
        "upstream_dirty": bool(upstream_status["stdout"]),
    }


def build_audit():
    return {
        "platform": collect_platform_info(),
        "python": collect_python_info(),
        "cpu": collect_cpu_info(),
        "torch_cuda": collect_torch_info(),
        "nvidia": collect_nvidia_info(),
        "packages": collect_package_info(),
        "git": collect_git_info(),
    }


def main():
    audit = build_audit()

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_PATH, "w", encoding="utf-8") as file:
        json.dump(audit, file, indent=2)

    print(f"Environment audit written to: {REPORT_PATH}")


if __name__ == "__main__":
    main()