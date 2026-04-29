"""Interface for pluggable optimization advisors."""

from abc import ABC, abstractmethod


class BaseOptimizer(ABC):
    """Abstract base for optimization suggestion engines."""

    name: str = "base"

    @abstractmethod
    def generate_advice(self, extraction: dict, simulations: dict) -> dict:
        """Generate optimization advice from extraction + simulation results."""