import pytest
from unittest.mock import MagicMock
from src.agents.issuer_agent import IssuerAgent

@pytest.fixture
def mock_repo():
    repo = MagicMock()
    issue = MagicMock()
    issue.number = 42
    issue.html_url = "https://github.com/owner/repo/issues/42"
    issue.title = "Fix bug"
    issue.state = "open"
    repo.create_issue.return_value = issue
    repo.get_issues.return_value = [issue]
    return repo

@pytest.fixture
def issuer(mock_repo):
    agent = IssuerAgent(name="Issuer")
    agent.repo = mock_repo
    return agent

def test_create_issue_returns_dict_with_number_and_url(issuer, mock_repo):
    result = issuer.create_issue("Fix bug", "Details", ["bug"])
    assert result["issue_number"] == 42
    assert "42" in result["issue_url"]
    mock_repo.create_issue.assert_called_once()

def test_list_open_issues_returns_list(issuer):
    issues = issuer.list_open_issues()
    assert isinstance(issues, list) and issues[0]["number"] == 42

def test_add_comment_calls_github_api(issuer, mock_repo):
    mi = MagicMock(); mock_repo.get_issue.return_value = mi
    issuer.add_comment(42, "LGTM")
    mock_repo.get_issue.assert_called_once_with(42)
    mi.create_comment.assert_called_once_with("LGTM")

def test_close_issue_calls_edit(issuer, mock_repo):
    mi = MagicMock(); mock_repo.get_issue.return_value = mi
    issuer.close_issue(42)
    mi.edit.assert_called_once_with(state="closed")

def test_run_creates_issue_from_task(issuer):
    result = issuer.run({"task": "Do X"})
    assert all(k in result for k in ["issue_number","issue_url","title"])
