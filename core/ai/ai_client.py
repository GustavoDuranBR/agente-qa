from abc import ABC, abstractmethod


class AIClient(ABC):
    """
    Interface base para qualquer cliente de IA.
    Permite trocar implementação sem impacto no sistema.
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass
