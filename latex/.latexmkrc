# latexmk-Konfiguration für das Buchprojekt.
#
# Aufruf via Makefile (im Repo-Root): `make` baut alice-und-bob-im-chiffrenland.tex (Hauptbuch).
# PDF und Build-Artefakte landen in ../build/latex/, das Makefile
# kopiert das fertige PDF nach ../pdf/.

$pdf_mode = 5;        # XeLaTeX
# -shell-escape ist nötig für minted (Pygments) und unseren \pythoncodeteil.
$xelatex = 'xelatex -interaction=nonstopmode -synctex=1 -shell-escape -file-line-error %O %S';

$out_dir = '../build/latex';

@default_files = ('alice-und-bob-im-chiffrenland.tex');
