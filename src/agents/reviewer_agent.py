from src.agents.base_agent import BaseAgent
from src.tools.code_tools import read_file, run_pytest

class ReviewerAgent(BaseAgent):
    def __init__(self, name: str = "Reviewer", model: str = "claude-opus-4-5") -> None:
        super().__init__(name=name, model=model)
    def read_file(self, path: str) -> str: return read_file(path)
    def run_tests(self, test_path: str) -> dict: return run_pytest(test_path)
    def check_code_quality(self, path: str) -> dict:
        issues = []
        try:
            content = read_file(path)
        except FileNotFoundError:
            return {"passed": False, "issues": [f"File not found: {path}"]}
        for i, line in enumerate(content.splitlines(), 1):
            s = line.rstrip()
            if s == "except:":
                issues.append(f"Line {i}: bare except:")
            if len(s) > 120:
                issues.append(f"Line {i}: exceeds 120 chars ({len(s)})")
        return {"passed": not issues, "issues": issues}
    def run(self, context: dict) -> dict:
        quality_issues = []
        for path in context.get("files_written", []):
            r = self.check_code_quality(path)
            if not r["passed"]: quality_issues.extend(r["issues"])
        results = self.run_tests("tests/")
        approved = results["failed"] == 0 and not quality_issues
        if approved:
            feedback = "LGTM. All tests pass and code quality checks passed."
        else:
            parts = []
            if results["failed"]: parts.append(f"{results['failed']} test(s) failing.")
            if quality_issues: parts.append("Quality: " + "; ".join(quality_issues))
            feedback = " ".join(parts)
        return {"approved": approved, "feedback": feedback, "test_results": results}
