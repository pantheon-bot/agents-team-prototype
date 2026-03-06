import os, pytest
from unittest.mock import MagicMock, patch
from src.agents.developer_agent import DeveloperAgent

@pytest.fixture
def developer(): return DeveloperAgent(name="Developer")

def test_read_file_returns_content(developer, tmp_path):
    f = tmp_path/"s.py"; f.write_text("x=1")
    assert developer.read_file(str(f)) == "x=1"

def test_write_file_creates_file(developer, tmp_path):
    p = str(tmp_path/"o.py"); developer.write_file(p, "y=2")
    assert os.path.exists(p) and open(p).read() == "y=2"

def test_list_files_returns_files(developer, tmp_path):
    (tmp_path/"a.py").write_text(""); (tmp_path/"b.py").write_text("")
    assert len(developer.list_files(str(tmp_path))) == 2

def test_run_tests_returns_dict_with_passed_failed(developer):
    with patch("src.tools.code_tools.subprocess.run") as m:
        m.return_value = MagicMock(returncode=0, stdout="2 passed", stderr="")
        r = developer.run_tests("tests/")
    assert all(k in r for k in ["passed","failed","output"])

def test_run_produces_files_written_and_summary(developer):
    with patch.object(developer, "run_tests") as m:
        m.return_value = {"passed":1,"failed":0,"output":""}
        r = developer.run({"issue_number":1,"issue_title":"T","issue_body":"B"})
    assert isinstance(r["files_written"],list) and "summary" in r
