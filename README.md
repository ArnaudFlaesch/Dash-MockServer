# Dash-MockServer

[![Python CI](https://github.com/ArnaudFlaesch/Dash-MockServer/actions/workflows/ci.yml/badge.svg)](https://github.com/ArnaudFlaesch/Dash-MockServer/actions/workflows/ci.yml)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=ArnaudFlaesch_Dash-MockServer&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=ArnaudFlaesch_Dash-MockServer)
[![Codacy Badge](https://app.codacy.com/project/badge/Grade/a306ad3db39042be81dc772bd5325506)](https://app.codacy.com/gh/ArnaudFlaesch/Dash-MockServer/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade)
[![Known Vulnerabilities](https://snyk.io/test/github/ArnaudFlaesch/Dash-MockServer/badge.svg)](https://snyk.io/test/github/ArnaudFlaesch/Dash-MockServer)

## Description

Serveur Flask qui renvoie des réponses JSON figées pour les API externes
utilisées par Dash (OpenWeather, Steam, Strava, Airparif).

## Prérequis

- Python 3.15
- Docker (facultatif, pour construire et lancer l'image)

## Installation

```bash
pip install --require-hashes -r requirements-dev.txt
```

## Démarrage

```bash
flask --app app run
```

Le serveur écoute sur `http://localhost:5000`. Les requêtes (GET ou POST) dont
le chemin contient un fragment listé dans `MOCKED_RESPONSES` (`app.py`)
reçoivent le fichier correspondant de `static/` ; tout autre chemin renvoie
`Not found`.

## Tests

```bash
python -m pytest --cov=app
```

## Lint

```bash
ruff check .
ruff format --check .
```

## Ajouter un endpoint simulé

1. Placer la réponse JSON dans `static/<service>/`.
2. Ajouter une entrée `(fragment de chemin, fichier)` dans `MOCKED_RESPONSES`,
   avant toute entrée dont le fragment le contient.
3. Ajouter la route dans `test_mocked_routes` de `test_app.py`.

## Mise à jour des dépendances

Modifier `requirements.in` (exécution) ou `requirements-dev.in` (tests et lint),
puis régénérer les fichiers verrouillés avec leurs empreintes :

```bash
pip-compile --generate-hashes --allow-unsafe --strip-extras --no-emit-index-url -o requirements.txt requirements.in
pip-compile --generate-hashes --allow-unsafe --strip-extras --no-emit-index-url -o requirements-dev.txt requirements-dev.in
```

## Intégration continue et déploiement

La CI publie l'image sur `ghcr.io/arnaudflaesch/dash-mockserver` (`latest` sur
`master`, le nom de la branche ailleurs). Pour la construire en local :

```bash
docker build -t dash-mockserver .
docker run -p 5000:5000 dash-mockserver
```
