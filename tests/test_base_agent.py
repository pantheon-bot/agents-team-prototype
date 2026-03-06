import pytest
from src.agents.base_agent import BaseAgent

def test_base_agent_cannot_be_instantiated():
    with pytest.raises(TypeError): BaseAgent(name="test")  # type: ignore

def test_subclass_must_implement_run():
    class I(BaseAgent): pass
    with pytest.raises(TypeError): I(name="i")  # type: ignore

def test_describe_returns_name_and_class():
    class C(BaseAgent):
        def run(self, ctx): return {}
    a = C(name="X")
    assert "X" in a.describe() and isinstance(a.describe(), str)
