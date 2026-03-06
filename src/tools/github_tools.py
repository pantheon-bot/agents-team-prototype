from typing import Optional
from github import Github

def get_github_client(token: str) -> Github:
    return Github(token)

def create_github_issue(repo, title: str, body: str, labels: Optional[list] = None) -> dict:
    kw: dict = {"title": title, "body": body}
    if labels: kw["labels"] = labels
    issue = repo.create_issue(**kw)
    return {"issue_number": issue.number, "issue_url": issue.html_url, "title": issue.title}

def close_github_issue(repo, issue_number: int) -> None:
    repo.get_issue(issue_number).edit(state="closed")

def add_issue_comment(repo, issue_number: int, comment: str) -> None:
    repo.get_issue(issue_number).create_comment(comment)

def list_open_issues(repo) -> list:
    return [{"number": i.number, "title": i.title, "url": i.html_url}
            for i in repo.get_issues(state="open")]
