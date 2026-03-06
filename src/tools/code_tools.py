import subprocess
from pathlib import Path

def read_file(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")

def write_file(path: str, content: str) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

def list_files(directory: str) -> list:
    return [str(p) for p in Path(directory).iterdir() if p.is_file()]

def run_pytest(test_path: str) -> dict:
    result = subprocess.run(
        ["python3", "-m", "pytest", test_path, "-v", "--tb=short"],
        capture_output=True, text=True,
    )
    output = result.stdout + result.stderr
    passed = failed = 0
    for line in output.splitlines():
        if " passed" in line:
            for tok in line.split():
                try: passed = int(tok); break
                except ValueError: continue
        if " failed" in line:
            for tok in line.split():
                try: failed = int(tok); break
                except ValueError: continue
    return {"passed": passed, "failed": failed, "output": output}
