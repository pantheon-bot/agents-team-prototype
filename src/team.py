from typing import Any

class AgentsTeam:
    def __init__(self, issuer: Any, developer: Any, reviewer: Any) -> None:
        self.issuer = issuer
        self.developer = developer
        self.reviewer = reviewer
    def run_workflow(self, task: str) -> dict:
        issue = self.issuer.run({"task": task})
        dev = self.developer.run({
            "issue_number": issue["issue_number"],
            "issue_title": issue.get("title", ""),
            "issue_body": issue.get("body", task),
        })
        review = self.reviewer.run({
            "files_written": dev.get("files_written", []),
            "test_results": dev.get("test_results", {}),
        })
        closed = False
        if review.get("approved"):
            self.issuer.close_issue(issue["issue_number"])
            closed = True
        return {"issue_number": issue["issue_number"], "issue_url": issue["issue_url"],
                "dev_result": dev, "review_result": review, "closed": closed}
