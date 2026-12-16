# Build-Targets für das Buchprojekt.
#
# `make` / `make buch`   baut das Hauptbuch nach pdf/alice-und-bob-im-chiffrenland.pdf.
# `make alles`          baut alle PDFs (CI und Release; derzeit nur das Hauptbuch).
# `make test-code`       prüft alle Python-Snippets syntaktisch.
# `make clean`           räumt Build-Artefakte und PDFs auf.
# `make shell`           öffnet eine Subshell im latex/-Verzeichnis.
# `make container`       baut das Buch im Container (siehe BUILD.md).
#
# LaTeX-Zwischendateien landen unter build/latex/, fertige PDFs werden
# nach pdf/ kopiert. Beide sind gitignored.
#
# Auszüge pro Besuchstag und Werkstattbögen bekommen eigene Targets,
# sobald es die ersten Etappen gibt (Muster: Schwesterprojekt
# redundancy-book).

LATEX_DIR  := latex
CODE_DIR   := $(LATEX_DIR)/code
BUILD_DIR  := build/latex
PDF_DIR    := pdf
HAUPTBUCH  := alice-und-bob-im-chiffrenland

# Auszüge zum Einzeldruck: je ein Master latex/<name>.tex über auszug-rumpf.tex.
AUSZUEGE   := chiffrenland-einfuehrung chiffrenland-etappe1 chiffrenland-etappe2 chiffrenland-etappe3

.PHONY: all alles buch auszuege $(AUSZUEGE) gitinfo clean shell test-code dateien container container-clean

all: buch

# `make alles` baut jedes PDF, das CI und Release hochladen. Im Moment ist
# das nur das Hauptbuch; Auszüge pro Besuchstag und Werkstattbögen kommen
# hier dazu, sobald es sie gibt.
alles: buch auszuege

# --- Hauptbuch -------------------------------------------------------
# latexmk gibt beim Cold-Start einen non-zero Exit-Code zurück, obwohl
# das PDF erfolgreich gebaut wird (Glossar braucht zwei Durchläufe,
# hyperref-Warnings beim ersten Durchlauf). Wir tolerieren das mit dem
# vorangestellten "-" und prüfen am Ende explizit auf das PDF.
# Git-Stand fürs Impressum: schreibt latex/_gitinfo.tex (gitignored) mit
# Branch, Kurz-Hash und Datum. Details in latex/scripts/gitinfo.py.
gitinfo:
	@python3 $(LATEX_DIR)/scripts/gitinfo.py

buch: test-code gitinfo
	mkdir -p $(BUILD_DIR)/kapitel $(PDF_DIR) $(LATEX_DIR)/.snippets
	-cd $(LATEX_DIR) && latexmk -f $(HAUPTBUCH).tex
	@cp $(BUILD_DIR)/$(HAUPTBUCH).pdf $(PDF_DIR)/
	@# Bastelbögen: latexmk -f baut trotz Fehler weiter, deshalb hier hart prüfen.
	@if grep -qE "(Bastel|Werkstatt)bogen-Fehler" $(BUILD_DIR)/$(HAUPTBUCH).log; then \
	    grep -E "(Bastel|Werkstatt)bogen-Fehler" $(BUILD_DIR)/$(HAUPTBUCH).log; \
	    echo "FEHLER: Ein Bogen passt nicht auf sein Blatt (Bastelbogen: Ausschneiden würde Inhalt zerstören)."; exit 1; fi
	@grep -E "(Bastel|Werkstatt)bogen ok" $(BUILD_DIR)/$(HAUPTBUCH).log || true
	@test -f $(PDF_DIR)/$(HAUPTBUCH).pdf && echo "OK $(PDF_DIR)/$(HAUPTBUCH).pdf"

# --- Auszüge ---------------------------------------------------------
# `make auszuege` baut Einführung und jede Etappe als eigenes PDF. Die
# Bogenprüfung läuft für jedes PDF einzeln, weil die Seitenlage (links/rechts,
# Vorder-/Rückseite) vom jeweiligen PDF abhängt, nicht vom Buch.
auszuege: $(AUSZUEGE)

$(AUSZUEGE): test-code gitinfo
	mkdir -p $(BUILD_DIR)/kapitel $(PDF_DIR) $(LATEX_DIR)/.snippets
	-cd $(LATEX_DIR) && latexmk -f $@.tex
	@cp $(BUILD_DIR)/$@.pdf $(PDF_DIR)/
	@if grep -qE "(Bastel|Werkstatt)bogen-Fehler" $(BUILD_DIR)/$@.log; then \
	    grep -E "(Bastel|Werkstatt)bogen-Fehler" $(BUILD_DIR)/$@.log; \
	    echo "FEHLER: Ein Bogen passt in $@ nicht auf sein Blatt."; exit 1; fi
	@grep -E "(Bastel|Werkstatt)bogen ok" $(BUILD_DIR)/$@.log || true
	@test -f $(PDF_DIR)/$@.pdf && echo "OK $(PDF_DIR)/$@.pdf"

# --- Code-Sanity ----------------------------------------------------
# Syntaxprüfung aller Python-Snippets vor dem LaTeX-Build.
# -B unterdrückt das Schreiben von .pyc-Dateien.
test-code:
	@find $(CODE_DIR) -name "*.py" -type f -print0 \
	    | xargs -0 -I {} python3 -B -m py_compile {}
	@echo "OK Alle Python-Snippets syntaktisch sauber"
	@python3 $(LATEX_DIR)/scripts/dateien_abgleich.py --pruefen

# --- Dateien für Greta ----------------------------------------------
# dateien/ ist die Download-Seite (GitHub Pages, .github/workflows/pages.yml):
# Material für die Arbeit und, getrennt davon, Musterlösungen des Codes.
# Beides sind Kopien aus latex/code/. Nach jedem Lauf eines Materialskripts
# und nach jeder Änderung an einer Python-Datei aufrufen; test-code bricht
# ab, wenn die Kopien veraltet sind oder auf der Seite ein Link fehlt.
dateien:
	@python3 $(LATEX_DIR)/scripts/dateien_abgleich.py

clean:
	cd $(LATEX_DIR) && latexmk -C
	rm -rf $(BUILD_DIR) $(PDF_DIR) $(LATEX_DIR)/.snippets

shell:
	cd $(LATEX_DIR) && exec $$SHELL

# --- Container-Build -------------------------------------------------
# Engine-Auto-Detection: bevorzugt Apple `container`, Fallback Docker.
# Erzwungene Engine: `ENGINE=docker make container`.
container:
	./build/in-container.sh

container-clean:
	./build/in-container.sh clean
