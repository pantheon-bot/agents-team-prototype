import os
from typing import Any, Optional
from src.agents.base_agent import BaseAgent
from src.tools.github_tools import (
    add_issue_comment, close_github_issue, create_github_issue,
    get_github_client, list_open_issues,
)

class IssuerAgent(BaseAgent):
    def __init__(self, name: str = "Issuer", token: Optional[str] = None,
                 repo_name: Optional[str] = None, model: str = "claude-opus-4-5") -> None:
        super().__init__(name=name, model=model)
        self._token = token or os.getenv("GITHUB_TOKEN", "")
        self._repo_name = repo_name or os.getenv("GITHUB_REPO", "")
        self.repo: Any = None
    def _get_repo(self) -> Any:
        if self.repo is not None: return self.repo
        if not self._token or not self._repo_name: return None
        self.repo = get_github_client(self._token).get_repo(self._repo_name)
        return self.repo
    def create_issue(self, title: str, body: str, labels: Optional[list] = None) -> dict:
        return create_github_issue(self.repo, title, body, labels)
    def list_open_issues(self) -> list:
        return list_open_issues(self.repo)
    def add_comment(self, issue_number: int, comment: str) -> None:
        add_issue_comment(self.repo, issue_number, comment)
    def close_issue(self, issue_number: int) -> None:
        close_github_issue(self.repo, issue_number)
    def run(self, context: dict) -> dict:
        task: str = context["task"]
        result = self.create_issue(f"Task: {task[:60]}", task)
        return {"issue_number": result["issue_number"], "issue_url": result["issue_url"],
                "title": result["title"], "body": task}
