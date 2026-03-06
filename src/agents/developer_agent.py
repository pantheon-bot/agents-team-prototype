from src.agents.base_agent import BaseAgent
from src.tools.code_tools import list_files, read_file, run_pytest, write_file

class DeveloperAgent(BaseAgent):
    def __init__(self, name: str = "Developer", model: str = "claude-opus-4-5") -> None:
        super().__init__(name=name, model=model)
    def read_file(self, path: str) -> str: return read_file(path)
    def write_file(self, path: str, content: str) -> None: write_file(path, content)
    def list_files(self, directory: str) -> list: return list_files(directory)
    def run_tests(self, test_path: str) -> dict: return run_pytest(test_path)
    def run(self, context: dict) -> dict:
        n = context.get("issue_number", 0)
        title = context.get("issue_title", "")
        body = context.get("issue_body", "")
        path = f"src/generated/issue_{n}_fix.py"
        lines = [
            f"# Fix for issue #{n}: {title}",
            f"# Task: {body[:200]}",
            "",
            "def fix() -> str:",
            "    return f'Fix applied for issue #{n}: {title}'",
        ]
        self.write_file(path, "\n".join(lines) + "\n")
        results = self.run_tests("tests/")
        return {"files_written": [path], "test_results": results,
                "summary": f"Issue #{n}: {results['passed']} passed, {results['failed']} failed."}
