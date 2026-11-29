# testgen-ia

Générateur de squelettes de tests unitaires pytest avec un modèle de langage (Python, Docker).

## Principe
Le script lit un fichier Python, repère ses fonctions (module `ast`) et demande à un modèle de langage local (Ollama, modèle qwen2.5-coder:1.5b) d'écrire un squelette de test pytest pour chacune.

## Utilisation
1. Installer Ollama puis : `ollama pull qwen2.5-coder:1.5b`
2. `pip install requests`
3. `python generate_tests.py sample.py`
4. `pytest`

## Exemple
`sample.py` contient les fonctions `add` et `divide`. Le script génère `test_sample.py`.
Sur 4 tests générés, 3 passaient et 1 était faux (le modèle supposait une erreur de dépassement qui n'existe pas en Python). Le test a été corrigé à la main : les squelettes générés doivent toujours être relus et exécutés.

## Limites et pistes
- Petit modèle local : des erreurs sont possibles.
- Amélioration possible : relancer pytest automatiquement et redemander une correction au modèle.
