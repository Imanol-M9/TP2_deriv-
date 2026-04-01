from expression import Expression


class Polynome(Expression):
    """Polynome represente par une liste de coefficients [a0, a1, a2, ...]."""

    def __init__(self, equation):
        self.equation = equation

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        valeur_fx = float()
        for degree in range(0, len(self.equation)):
            valeur_fx += x**degree * self.equation[degree]

        return valeur_fx

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        derivation = list()
        for degree in range(1, len(self.equation)):
            derivation.append(degree * self.equation[degree])
        return Polynome(derivation)

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        equation_str = str()
        for degree in range(len(self.equation) - 1, -1, -1):
            if self.equation[degree] == 0:
                pass
            elif degree == 0:
                equation_str += f"{self.equation[degree]}"
            elif degree == 1:
                if self.equation[degree] == 1:
                    equation_str += "x + "
                else:
                    equation_str += f"{self.equation[degree]}x + "
            else:
                if self.equation[degree] == 1:
                    equation_str += f"x^{degree} + "
                else:
                    equation_str += f"{self.equation[degree]}x^{degree} + "
        try:
            if equation_str[-2] == "+":
                equation_str = equation_str[: len(equation_str) - 3]
            return f"({equation_str})"
        except IndexError:
            return f"({equation_str})"
