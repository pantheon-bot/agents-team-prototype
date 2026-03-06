from abc import ABC, abstractmethod

class BaseAgent(ABC):
    def __init__(self, name: str, model: str = "claude-opus-4-5") -> None:
        self.name = name
        self.model = model
        self._history: list = []
    @abstractmethod
    def run(self, context: dict) -> dict:
        raise NotImplementedError
    def describe(self) -> str:
        return f"{self.name} ({self.__class__.__name__})"
