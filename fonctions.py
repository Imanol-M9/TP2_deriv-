from expression import Expression
from operations import Multiplication
from polynome import Polynome
import math


class Sin(Expression):
    """Expression representant sin(u)."""

    def __init__(self, equation):
        self.equation = equation

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return math.sin(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return Multiplication(Cos(self.equation), self.equation.deriver())

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"sin{self.equation}"


class Cos(Expression):
    """Expression representant cos(u)."""

    def __init__(self, equation):
        self.equation = equation

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return math.cos(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return Multiplication(
            Polynome([-1]), Multiplication(Sin(self.equation), self.equation.deriver)
        )

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"cos{self.equation}"


class Exp(Expression):
    """Expression representant exp(u)."""

    def __init__(self, equation):
        self.equation = equation

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return math.exp(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return Multiplication(self.equation.deriver(), Exp(self.equation))

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"e^{self.equation}"
