"""Modèle simplifié en air calme. Paramètres illustratifs."""
from math import isfinite


def calcul(vitesse_kmh, rho=1.2, cx=0.30, surface=2.0):
    """Renvoie la force en N et la puissance en kW."""
    if not all(isfinite(x) for x in (vitesse_kmh, rho, cx, surface)):
        raise ValueError("Utiliser des nombres finis.")
    if vitesse_kmh < 0 or min(rho, cx, surface) <= 0:
        raise ValueError("Vitesse négative ou paramètre non positif.")
    v = vitesse_kmh / 3.6
    force = 0.5 * rho * cx * surface * v * v
    puissance = force * v / 1000
    if not isfinite(force) or not isfinite(puissance):
        raise ValueError("Valeur trop grande.")
    return force, puissance
