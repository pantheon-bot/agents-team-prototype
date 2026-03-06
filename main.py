from unittest.mock import MagicMock
from src.agents.developer_agent import DeveloperAgent
from src.agents.issuer_agent import IssuerAgent
from src.agents.reviewer_agent import ReviewerAgent
from src.team import AgentsTeam

def demo_with_mocks() -> None:
    issuer = IssuerAgent(name="Issuer")
    developer = DeveloperAgent(name="Developer")
    reviewer = ReviewerAgent(name="Reviewer")
    mr = MagicMock()
    mi = MagicMock()
    mi.number = 1
    mi.html_url = "https://github.com/demo/repo/issues/1"
    mi.title = "Add greeting feature"
    mr.create_issue.return_value = mi
    mr.get_issues.return_value = [mi]
    mr.get_issue.return_value = mi
    issuer.repo = mr
    team = AgentsTeam(issuer=issuer, developer=developer, reviewer=reviewer)
    print("\n=== Agents Team Prototype Demo ===")
    for a in [issuer, developer, reviewer]: print(f"  {a.describe()}")
    result = team.run_workflow("Add a greeting function that returns Hello World")
    print(f"\n  Issue #{chr(123)}result['issue_number']{chr(125)} -> {chr(123)}result['issue_url']{chr(125)}")
    print(f"  Files: {chr(123)}result['dev_result']['files_written']{chr(125)}")
    print(f"  Tests: {chr(123)}result['dev_result']['test_results']['passed']{chr(125)} passed")
    print(f"  Review: {chr(123)}result['review_result']['feedback']{chr(125)}")
    print(f"  Closed: {chr(123)}result['closed']{chr(125)}")
    print("\n=== Done ===")

if __name__ == "__main__":
    demo_with_mocks()
