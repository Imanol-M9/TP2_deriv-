from expression import Expression


class Polynome(Expression):
    """Polynome represente par une liste de coefficients [a0, a1, a2, ...]."""

    def __init__(self, equation):
        self.equation = equation
        print(self.equation)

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
            if degree == 0:
                equation_str += f"{self.equation[degree]}"
            else:
                equation_str += f"{self.equation[degree]}x^{degree} + "
        return equation_str
