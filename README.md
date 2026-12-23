# Traînée automobile

À vitesse stabilisée, quelle puissance faut-il pour compenser la résistance de l’air ? Ce projet utilise GitHub pour suivre le développement d’un calculateur Python. Il permet de comparer des vitesses et des coefficients de traînée.

## Exécution

Avec Python 3.9 ou plus récent, sans paquet externe, ouvrir un terminal à la racine du dossier extrait.

```sh
python src/main.py 36 72 90 108 130
python src/main.py 90 --cx 0.24 --surface 2 --rho 1.2
python -m unittest discover -s src -v
```

Selon le système, remplacer python par python3 ou py. À 90 km/h, la première configuration donne 225 N et 5,625 kW, la seconde 180 N et 4,500 kW.

## Fonctionnement

- src/aero.py convertit les km/h en m/s, contrôle les valeurs et calcule F = ρ Cx S v² / 2 puis P = F v / 1000 en kW.
- src/main.py traite les arguments avec argparse et affiche un tableau.
- src/test_aero.py utilise unittest pour contrôler les résultats et les cas limites.
- src/trainee.algo est un pseudo-code lisible dans un éditeur de texte. La version exécutable est en Python.

Hypothèses illustratives : air calme, ρ = 1,2 kg/m³, Cx = 0,30, surface frontale de 2 m². Le calcul exclut les pneus, la pente et les pertes mécaniques.

Source : [NASA Glenn, Drag Equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/).

Prototypage, tests et documentation réalisés avec l’aide de ChatGPT.
