from expression import Expression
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
        return Cos(self.equation)

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"sin({self.equation})"


class Cos(Expression):
    """Expression representant cos(u)."""

    def __init__(self, equation):
        self.equation = equation

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return math.cos(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return -Sin(self.equation)

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"cos({self.equation})"


class Exp(Expression):
    """Expression representant exp(u)."""

    def __init__(self, equation):
        self.equation = equation

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return math.exp(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return Exp(self.equation)

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"e^({self.equation})"
