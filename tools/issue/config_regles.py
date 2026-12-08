"""Chargement des règles métier (regles.toml) et des prompts (prompts/*.md).

Les valeurs du code servent de défaut : si un fichier est absent ou invalide, l'outil fonctionne avec elles.
Emplacements surchargeables par variables d'environnement :
  ALBERT_REGLES  → chemin du fichier de règles (défaut : regles.toml à côté de ce fichier)
  ALBERT_PROMPTS → dossier des prompts (défaut : prompts/ à côté de ce fichier)
"""
import os
import sys
import tomllib
from pathlib import Path

_BASE = Path(__file__).resolve().parent
REGLES_PATH = Path(os.environ.get("ALBERT_REGLES") or _BASE / "regles.toml")
PROMPTS_DIR = Path(os.environ.get("ALBERT_PROMPTS") or _BASE / "prompts")

_regles: dict | None = None


def regles() -> dict:
    """Contenu de regles.toml ({} si absent ou invalide : les valeurs par défaut du code s'appliquent)."""
    global _regles
    if _regles is None:
        _regles = {}
        if REGLES_PATH.is_file():
            try:
                _regles = tomllib.loads(REGLES_PATH.read_text(encoding="utf-8"))
            except (tomllib.TOMLDecodeError, OSError) as e:
                print(f"⚠️  {REGLES_PATH.name} invalide, valeurs par défaut utilisées : {e}", file=sys.stderr)
    return _regles


def regle(chemin: str, defaut):
    """Valeur d'une règle par chemin pointé (ex. 'vaccination.maladies'), ou le défaut si absente."""
    noeud = regles()
    for cle in chemin.split("."):
        if not isinstance(noeud, dict) or cle not in noeud:
            return defaut
        noeud = noeud[cle]
    return noeud


def prompt(nom: str, defaut: str) -> str:
    """Prompt prompts/<nom>.md s'il existe et n'est pas vide, sinon le texte par défaut du code."""
    fichier = PROMPTS_DIR / f"{nom}.md"
    if fichier.is_file():
        texte = fichier.read_text(encoding="utf-8").strip()
        if texte:
            return texte + "\n"
    return defaut
