"""Interface du calculateur."""
import argparse
from aero import calcul


def main():
    parser = argparse.ArgumentParser(description="Traînée automobile en air calme")
    parser.add_argument("vitesses", type=float, nargs="+", help="vitesses en km/h")
    parser.add_argument("--cx", type=float, default=0.30)
    parser.add_argument("--surface", type=float, default=2.0, help="surface en m²")
    parser.add_argument("--rho", type=float, default=1.2, help="masse volumique en kg/m³")
    args = parser.parse_args()
    try:
        lignes = [(v, *calcul(v, args.rho, args.cx, args.surface)) for v in args.vitesses]
    except ValueError as erreur:
        parser.error(str(erreur))
    print("    km/h |  Force (N) | Puissance (kW)")
    for v, f, p in lignes:
        print(f"{v:8.2f} | {f:10.2f} | {p:14.3f}")


if __name__ == "__main__":
    main()
