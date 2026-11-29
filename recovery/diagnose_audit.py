"""Run isolated fault probes against recovered audit function definitions.

Only reviewed function definitions are loaded; imports of ML packages, main(),
report writes, real subprocesses and environment changes are not executed.
Failures below describe defects in the recovered script, not Linux smoke tests.
"""

import argparse
import ast
import json
import re
import subprocess
from pathlib import Path
from unittest.mock import Mock


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    tree = ast.parse(args.source.read_text(encoding="utf-8"))
    functions = ast.Module(body=[node for node in tree.body if isinstance(node, ast.FunctionDef)],
                           type_ignores=[])
    process_stub = Mock()
    namespace = {"subprocess": process_stub, "re": re,
                 "PROJECT_ROOT": args.source.resolve().parents[1],
                 "UPSTREAM_PATH": args.source.resolve().parents[1] / "third_party/PromptAD"}
    exec(compile(functions, str(args.source), "exec"), namespace)
    findings = []

    process_stub.run.return_value = subprocess.CompletedProcess([], 128, "", "fatal: unavailable")
    observed = namespace["collect_git_info"]()
    git_defect = observed["project_dirty"] is False and observed["upstream_dirty"] is False
    findings.append({"id": "AUDIT-001", "scenario": "all Git commands exit 128",
                     "expected": "explicit error or unknown status; never clean",
                     "observed": observed, "status": "DEFECT_REPRODUCED" if git_defect else "NOT_REPRODUCED"})

    process_stub.run.side_effect = FileNotFoundError("nvidia-smi")
    try:
        observed = namespace["collect_nvidia_info"]()
    except FileNotFoundError as error:
        observed = {"exception": type(error).__name__, "message": str(error)}
        missing_defect = True
    else:
        missing_defect = False
    findings.append({"id": "AUDIT-002", "scenario": "nvidia-smi executable missing",
                     "expected": "structured unavailable result; audit continues",
                     "observed": observed, "status": "DEFECT_REPRODUCED" if missing_defect else "NOT_REPRODUCED"})

    process_stub.run.side_effect = None
    process_stub.run.return_value = subprocess.CompletedProcess([], 1, "", "driver unavailable")
    observed = namespace["collect_nvidia_info"]()
    findings.append({"id": "CONTROL-001", "scenario": "nvidia-smi exits nonzero",
                     "expected": "available=false", "observed": observed,
                     "status": "PASS" if observed["available"] is False else "FAIL"})

    process_stub.run.side_effect = [
        subprocess.CompletedProcess([], 0, "project-sha\n", ""),
        subprocess.CompletedProcess([], 0, " M file.py\n", ""),
        subprocess.CompletedProcess([], 0, "upstream-sha\n", ""),
        subprocess.CompletedProcess([], 0, "", ""),
    ]
    observed = namespace["collect_git_info"]()
    findings.append({"id": "CONTROL-002", "scenario": "successful Git commands with dirty project",
                     "expected": "project_dirty=true; upstream_dirty=false", "observed": observed,
                     "status": "PASS" if observed["project_dirty"] and not observed["upstream_dirty"] else "FAIL"})

    optional = {"onnx", "onnxruntime", "cv2", "numpy"}
    unconditional = sorted({alias.name for node in tree.body if isinstance(node, ast.Import)
                            for alias in node.names if alias.name in optional})
    findings.append({"id": "AUDIT-003", "scenario": "optional ML package absent",
                     "expected": "record absence; continue audit", "unconditional_imports": unconditional,
                     "status": "STATIC_FINDING" if unconditional else "NOT_FOUND"})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"mode": "offline mocked diagnostic; not project test suite",
                                      "findings": findings}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(findings, indent=2))


if __name__ == "__main__":
    main()
