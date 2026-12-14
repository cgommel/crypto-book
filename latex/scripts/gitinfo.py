"""Schreibt latex/_gitinfo.tex mit Branch, Kurz-Hash und Datum fürs Impressum.

Aufruf (vom Makefile, Target `gitinfo`):  python3 latex/scripts/gitinfo.py

Ein "+" hinter dem Hash heißt: Beim Bauen gab es Änderungen, die noch
nicht committet waren — das PDF entspricht dann NICHT genau diesem Commit.
Ohne git (im Build-Container ist keines installiert) bleibt eine vorhandene
_gitinfo.tex unangetastet: build/in-container.sh und die CI rufen dieses
Skript vorher auf dem Host auf, der Stand wandert also als Datei in den
Container. Fehlt auch die Datei, stehen "unbekannt"-Werte drin; der Build
läuft trotzdem.

In GitHub Actions ist HEAD bei Tags und Pull-Requests abgelöst; dann kommt
der Name aus GITHUB_HEAD_REF (PR) bzw. GITHUB_REF_NAME (Tag, Branch).
"""

from __future__ import annotations

import datetime
import os
import subprocess
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "_gitinfo.tex"
REPO = ZIEL.parent.parent


def git(*argumente: str) -> str | None:
    """Ruft git im Repo auf; None, wenn git fehlt oder scheitert."""
    try:
        ergebnis = subprocess.run(
            ["git", *argumente], cwd=REPO, capture_output=True, text=True, check=True
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return ergebnis.stdout.strip()


def tex_sicher(text: str) -> str:
    """Branch-Namen dürfen '_' und '#' enthalten; für \\texttt entschärfen."""
    for zeichen in "\\{}":
        text = text.replace(zeichen, "")
    for zeichen in "_#%&$":
        text = text.replace(zeichen, "\\" + zeichen)
    return text


def main() -> None:
    sha = git("rev-parse", "--short=7", "HEAD")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    commitdatum = git("log", "-1", "--format=%cs")
    geaendert = git("status", "--porcelain")
    heute = datetime.date.today().isoformat()

    if sha is None:
        if ZIEL.exists():
            # Kein git, aber ein Stand vom Host: den nicht mit "unbekannt" überschreiben.
            print(f"Git-Stand: übernommen aus {ZIEL.name}")
            return
        sha, branch, datum = "unbekannt", "unbekannt", heute
    else:
        if branch == "HEAD":
            # Abgelöster HEAD (CI bei Tag/PR): Namen aus der Actions-Umgebung holen.
            branch = os.environ.get("GITHUB_HEAD_REF") or os.environ.get("GITHUB_REF_NAME") or branch
        if geaendert:
            sha += "+"
        datum = f"{heute} (Commit vom {commitdatum})"

    ZIEL.write_text(
        "% Erzeugt von latex/scripts/gitinfo.py — nicht einchecken.\n"
        f"\\def\\gitbranch{{{tex_sicher(branch or 'unbekannt')}}}\n"
        f"\\def\\gitsha{{{tex_sicher(sha)}}}\n"
        f"\\def\\gitdatum{{{datum}}}\n",
        encoding="utf-8",
    )
    print(f"Git-Stand: {branch} {sha}")


if __name__ == "__main__":
    main()
