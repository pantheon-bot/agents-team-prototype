import pytest
from unittest.mock import patch
from src.agents.reviewer_agent import ReviewerAgent

@pytest.fixture
def reviewer(): return ReviewerAgent(name="Reviewer")

def test_check_code_quality_passes_good_code(reviewer, tmp_path):
    f = tmp_path/"g.py"
    f.write_text("def add(a,b):\n    return a+b\n")
    r = reviewer.check_code_quality(str(f))
    assert r["passed"] is True and r["issues"] == []

def test_check_code_quality_fails_bare_except(reviewer, tmp_path):
    f = tmp_path/"b.py"
    f.write_text("try:\n    pass\nexcept:\n    pass\n")
    r = reviewer.check_code_quality(str(f))
    assert r["passed"] is False and len(r["issues"]) > 0

def test_run_returns_approved_true_when_tests_pass(reviewer, tmp_path):
    f = tmp_path/"i.py"; f.write_text("def f(): return 1\n")
    with patch.object(reviewer,"run_tests") as m:
        m.return_value={"passed":3,"failed":0,"output":""}
        r=reviewer.run({"files_written":[str(f)],"test_results":{}})
    assert r["approved"] is True and "feedback" in r

def test_run_returns_approved_false_when_tests_fail(reviewer, tmp_path):
    f = tmp_path/"i.py"; f.write_text("def f(): return 1\n")
    with patch.object(reviewer,"run_tests") as m:
        m.return_value={"passed":0,"failed":2,"output":""}
        r=reviewer.run({"files_written":[str(f)],"test_results":{}})
    assert r["approved"] is False
