"""Print read-only observations for the OC-001 review pilot.

Uses the original setup commit for reproducible document counts. No source,
evidence, Git metadata, boot setting or environment is changed.
"""

import hashlib
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REVISION = "61c46808c2915fbb253d7da1000b18f870867aa0"


def git_bytes(*args: str) -> bytes:
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(ROOT), *args],
        capture_output=True, check=True, timeout=30,
    ).stdout


def main() -> None:
    bom_cases = []
    for name in ("host_evidence.json", "host_evidence_admin.json"):
        data = (ROOT / "reports/recovery_2026-11-29" / name).read_bytes()
        try:
            json.loads(data.decode("utf-8"))
            strict = "PASS"
        except ValueError as error:
            strict = type(error).__name__
        json.loads(data.decode("utf-8-sig"))
        bom_cases.append({"file": name, "utf8_bom": data.startswith(b"\xef\xbb\xbf"),
                          "utf8_string_parser": strict, "utf8_sig_parser": "PASS"})

    tree = git_bytes("ls-tree", "-r", "--name-only", REVISION).decode().splitlines()
    scope = sorted(path for path in tree if path in {"README.md", "RECOVERY_STATUS.md"}
                   or path.startswith("docs/") and path.endswith(".md")
                   and not path.endswith("CODEX_HANDOFF_2026-11-29.md"))
    links = []
    for path in scope:
        text = git_bytes("show", f"{REVISION}:{path}").decode("utf-8")
        links.extend(target for target in re.findall(r"\]\(([^)]+)\)", text)
                     if "://" not in target and not target.startswith("#"))
    raw = (ROOT / "scripts/audit_environment.py").read_bytes()
    committed = git_bytes("show", f"{REVISION}:scripts/audit_environment.py")
    reference = ROOT / "docs/reference/PAD-ENG-PLAN-v2.0.pdf"
    pdf = {"sha256": hashlib.sha256(reference.read_bytes()).hexdigest()}
    try:
        from pypdf import PdfReader
    except ModuleNotFoundError:
        pdf["extraction"] = "NOT RUN: pypdf not available in this interpreter"
    else:
        reader = PdfReader(reference)
        pdf.update({"pages": len(reader.pages), "extraction": "PASS",
                    "page_11": reader.pages[10].extract_text(),
                    "page_12_gate_excerpt": reader.pages[11].extract_text().split("9. Phase 1")[0]})
    result = {
        "repository": str(ROOT), "head": git_bytes("rev-parse", "HEAD").decode().strip(),
        "scope_revision": REVISION, "bom_cases": bom_cases,
        "document_scope": {"definition": "README.md + RECOVERY_STATUS.md + docs/**/*.md except supplied historical handoff",
                           "files": scope, "markdown_count": len(scope), "relative_link_count": len(links)},
        "audit_source": {"worktree_bytes": len(raw), "committed_blob_bytes": len(committed),
                         "equal_after_crlf_to_lf": raw.replace(b"\r\n", b"\n") == committed},
        "pdf": pdf,
        "limits": "Read-only host observations; no WSL/runtime/test/CI or learning gate validation",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
