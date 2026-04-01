from expression import Expression


class Addition(Expression):
    """Expression representant u + v."""

    def __init__(self, gauche, droit):
        self.gauche = gauche
        self.droit = droit

    # f
    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return self.gauche.evaluer(x) + self.droit.evaluer(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return Addition(self.gauche.deriver() + self.droit.dervier())

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"{self.gauche} + {self.droit}"


class Multiplication(Expression):
    """Expression representant u * v."""

    def __init__(self, gauche, droit):
        self.gauche = gauche
        self.droit = droit

    def evaluer(self, x: float) -> float:
        """Retourne la valeur numerique de l'expression pour x."""
        return self.gauche.evaluer(x) * self.droit.evaluer(x)

    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        return Addition(
            Multiplication(self.gauche.deriver(), self.droit),
            Multiplication(self.gauche, self.droit.deriver()),
        )

    def __str__(self) -> str:
        """Retourne une representation lisible de l'expression."""
        return f"{self.gauche} * {self.droit}"
