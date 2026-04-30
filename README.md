# Démo `git init`

Petit dossier pour illustrer la mise sous suivi Git d'un projet existant.

## Étapes de la démo

1. `git status` → erreur, pas encore un dépôt.
2. `git init` → crée le dossier `.git/`.
3. `git status` → les fichiers apparaissent comme *untracked*.
4. Modifier un fichier (ex. `hello.py`) puis relancer `git status`.

## Contenu

- `hello.py` — fonction `saluer`.
- `calcul.py` — `addition` et `multiplication`.
