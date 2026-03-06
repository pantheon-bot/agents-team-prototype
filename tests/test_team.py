import pytest
from unittest.mock import MagicMock
from src.team import AgentsTeam

@pytest.fixture
def team():
    i=MagicMock(); i.run.return_value={"issue_number":1,"issue_url":"u","title":"T","body":"B"}
    d=MagicMock(); d.run.return_value={"files_written":["f"],"test_results":{"passed":2,"failed":0,"output":""},"summary":"ok"}
    r=MagicMock(); r.run.return_value={"approved":True,"feedback":"LGTM","test_results":{}}
    return AgentsTeam(issuer=i,developer=d,reviewer=r)

def test_run_workflow_returns_complete_result(team):
    r=team.run_workflow("task")
    assert all(k in r for k in ["issue_number","issue_url","dev_result","review_result","closed"])

def test_run_workflow_closes_issue_when_approved(team):
    r=team.run_workflow("task")
    assert r["closed"]; team.issuer.close_issue.assert_called_once_with(1)

def test_run_workflow_does_not_close_when_rejected():
    i=MagicMock(); i.run.return_value={"issue_number":5,"issue_url":"u","title":"T","body":"B"}
    d=MagicMock(); d.run.return_value={"files_written":[],"test_results":{"passed":0,"failed":1,"output":""},"summary":""}
    r=MagicMock(); r.run.return_value={"approved":False,"feedback":"no","test_results":{}}
    t=AgentsTeam(issuer=i,developer=d,reviewer=r)
    res=t.run_workflow("task")
    assert not res["closed"]; i.close_issue.assert_not_called()

def test_all_agents_have_correct_roles(team):
    assert all(hasattr(team,a) for a in ["issuer","developer","reviewer"])
