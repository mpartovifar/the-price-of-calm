# Der Preis der Ruhe

[English](README.md) · [Español](README.es.md) · **Deutsch**

![Der Preis der Ruhe: Kernergebnisse](presentation/infographic.de.png)

> **Ein laufendes Projekt, kein abgeschlossenes.** Vier Runden sind erledigt; die offene Arbeit steht in
> [`KANBAN.md`](KANBAN.md). Lesen Sie die [Grenzen](#stand-und-grenzen), bevor Sie eine Zahl zitieren.

Ein vorregistrierter Test einer Geschäftsgeschichte: *Zahlt sich Near-Shoring (Inditex/Zara) in
Rendite oder in Ruhe aus, verglichen mit grenzüberschreitender Ultra-Fast-Fashion (Temu-Eigentümer
PDD)?* Portfolioprojekt der Entscheidungswissenschaft: Datenpipeline, Inferenz, Vorregistrierung,
Tests, Dashboard und Thesis-Entwurf. Projekt zur explorativen Datenanalyse im Data-Science-Bootcamp
von The Bridge.

## Die Antwort

**Eine Aussage übersteht jede Runde: Inditex ist deutlich ruhiger als der Temu-Eigentümer (3,0-mal
weniger volatil in 2021-2024, 1,5-mal in ungesehenen Daten 2025-2026) und rund 40% weniger
idiosynkratisch volatil als vergleichbare europäische Modehändler.** Es gibt keine saisonale
Renditeprämie (16 Saisons), der April-Volumenanstieg ist vor allem Inditex' Ex-Dividenden-Tag,
und Inditex ist der einzige große börsennotierte Near-Shoring-Händler. Die Daten **können daher
nicht sagen, dass Near-Shoring der Grund ist**.

## Wie die Aussage eingegrenzt wurde

| Runde | Was sie tat | Ergebnis |
|---|---|---|
| 1. Erste Runde | Drei Hypothesen, 2021-2024, Ereignisfenster | Ruhe und Volumen hielten; kein Alpha gegen Temu |
| 2. Strengere Tests | HAC-Fehler, Marktmodell, Kalenderkontrollen, Holm-Korrektur | Alpha gegen den IBEX nicht mehr signifikant (p = 0,063); April-Volumen meist die Dividende |
| 3. Holdout | Saisons 2025-2026; Tests und erwartete Ergebnisse vor dem Datendownload committet | Nur die Volatilität bestätigt (1,5x, p < 0,001) |
| 4. Panel | Zehn Unternehmen, 2010-2026, Fama-French-Faktoren, zwei Epochen, Lieferkettendruck-Index | Keine saisonale Prämie; Inditex rund 40% ruhiger als europäische Wettbewerber |

Offene Arbeit steht in [`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md): ein Protokollentwurf für
einen Querschnitt von 30-50 Unternehmen. Die Teststärke-Rechnung zeigt, dass die zunächst
vorgeschlagene 15%-Äquivalenzgrenze bei dieser Größe nicht testbar ist.

## Was als Nächstes zu lesen ist

| Datei | Inhalt |
|---|---|
| [`KANBAN.md`](KANBAN.md) | Was erledigt ist und was als Nächstes kommt (englisch) |
| [`DEFENSE.md`](DEFENSE.md) | Bilanz, Gefahren für die Validität, schwierige Fragen (englisch) |
| [`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf) | Das Manuskript bisher, als eine PDF (englisch) |
| [`thesis/`](thesis/README.de.md) | Thesis-Entwurf, Literaturnotizen, Neuheitsprüfung, angenommene Entscheidungen |
| [`PREREGISTRATION.md`](PREREGISTRATION.md), [`PREREGISTRATION_PANEL.md`](PREREGISTRATION_PANEL.md), [`PREREGISTRATION_EXTENSION.md`](PREREGISTRATION_EXTENSION.md) | Holdout, Panel und die Erweiterung 2027-2028, vor ihren Daten festgelegt |
| [`reports/`](reports/) | Jede Tabelle und Abbildung hinter den obigen Zahlen, z. B. [`verdicts.md`](reports/tables/verdicts.md) |
| [`presentation/`](presentation/) | Präsentationen (Englisch, Spanisch, Deutsch), aus `content.py` erzeugt |
| [`src/data/sourcing/`](src/data/sourcing/README.de.md) | Belegprotokoll zum Beschaffungsmodell jedes Unternehmens |
| [`CHANGELOG.md`](CHANGELOG.md), [`Makefile`](Makefile), [`requirements.txt`](requirements.txt), [`tests/`](tests/), [`.github/workflows/`](.github/workflows/tests.yml) | Verlauf, Befehle, Abhängigkeiten, Tests und CI |

## Repository-Übersicht

Jede Datei und jeder Ordner ist von hier erreichbar (Daten, Berichte und Thesis-Kapitel über ihre Ordner).

| Pfad | Inhalt |
|---|---|
| [`src/main.py`](src/main.py) | Pipeline (CLI): Einlesen, Merkmale, Tests, Diagramme, Urteile |
| [`src/app.py`](src/app.py) | Streamlit-Dashboard für Fachbereiche (englisch): Antwort, Ruhe, Saisonalität, Belege, Grenzen |
| [`src/memoria.ipynb`](src/memoria.ipynb) | Ausgeführtes Berichts-Notebook (Spanisch) |
| [`src/notebooks/01_sandbox.ipynb`](src/notebooks/01_sandbox.ipynb) | Sandbox-Notebook |
| [`src/data/`](src/data/) | Eingefrorene CSV mit Prüfsummen: raw, holdout, panel, processed, sourcing |
| [`tests/`](tests/) | Testsuite, ohne Netzwerk |
| [`reports/`](reports/) | Erzeugte Tabellen und Abbildungen |
| [`thesis/`](thesis/) | Manuskript-Kapitel, Vorschlagsordner, Literatur, PDF-Generator |
| [`thesis/tools/check_references.py`](thesis/tools/check_references.py) | Prüft die Literatur gegen Crossref |
| [`presentation/`](presentation/) | Generatoren für Präsentation und Infografik und die drei Infografiken |
| [`Makefile`](Makefile) | Kurzbefehle: `make help` |
| [`requirements.txt`](requirements.txt) | Abhängigkeitsbereiche |
| [`requirements-lock.txt`](requirements-lock.txt) | Exakte geprüfte Versionen |
| [`ruff.toml`](ruff.toml) | Lint-Regeln |
| [`.github/workflows/tests.yml`](.github/workflows/tests.yml) | CI: Lint und Tests bei jedem Push |
| [`.changelog.cjs`](.changelog.cjs) | Einstellungen des Changelog-Generators |
| [`.changelog-package.json`](.changelog-package.json) | Paketdatei des Changelog-Generators |
| [`.gitignore`](.gitignore) | Von git ausgenommene Dateien |
| [`LICENSE`](LICENSE) | MIT-Lizenz |
| **Module in `src/utils/`** | [`__init__.py`](src/utils/__init__.py); [`config`](src/utils/config.py) Parameter, Pfade, Palette; [`audit`](src/utils/audit.py) Formprotokoll und NaN-Prüfungen; [`ingestion`](src/utils/ingestion.py) Download, Cache, Kalenderabgleich; [`features`](src/utils/features.py) Renditen, Basis 100, Ereignismaske; [`analysis`](src/utils/analysis.py) Tabellen und Tests zu H1, H2 und H3; [`robustness`](src/utils/robustness.py) Placebo-Fenster, je Saison, Intervalle; [`inference`](src/utils/inference.py) HAC-Fehler, Kalenderkontrollen, Holm; [`peers`](src/utils/peers.py) H&M als Kontrolle desselben Modells; [`external`](src/utils/external.py) INE-Hochzeiten und Bekleidungsumsätze; [`holdout`](src/utils/holdout.py) vorregistrierter Out-of-Sample-Test; [`factors`](src/utils/factors.py) Fama-French-Faktoren und Lieferkettenindex; [`panel`](src/utils/panel.py) Panelkurse und -renditen; [`panel_tests`](src/utils/panel_tests.py) Panelstudien A, B und C; [`sourcing`](src/utils/sourcing.py) Prüfung des Beschaffungsprotokolls; [`viz`](src/utils/viz.py) die vier 300-DPI-Diagramme |

## Reproduzieren

```bash
python -m venv .venv
source .venv/bin/activate            # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -r requirements.txt     # exakte Versionen: requirements-lock.txt
python src/main.py --offline         # komplette Pipeline aus den eingefrorenen Daten (ohne Netz)
python -m pytest tests/ -q           # die Testsuite, etwa eine Minute
streamlit run src/app.py             # Dashboard
python presentation/build.py         # Präsentationen und Infografiken in en, es, de
python thesis/build_pdf.py           # das Thesis-Manuskript als eine PDF (benötigt LibreOffice)
```

`make help` listet die Kurzbefehle (`make analysis`, `make panel`, `make holdout`, `make test`,
`make lint`, `make deck`, `make verify-data`). Ein Test schlägt fehl, wenn sich eine eingefrorene
CSV ändert, weil Yahoo Finance seine Historie überarbeitet; die obigen Zahlen lassen sich bis auf
die exakten Bytes im Repository zurückverfolgen.

## Stand und Grenzen

* Sechs Saisons sind wenig: gegen den IBEX ist nur ein mittlerer Überschuss über ~10,5% pro Saison
  erkennbar (~36% gegen PDD), und die beobachteten +4,4% bräuchten etwa 26 Saisons. Ein Nullergebnis
  schließt nur größere Effekte aus. PDD ist ein unvollkommener Temu-Stellvertreter.
* Mit einem einzigen Near-Shoring-Unternehmen lässt sich Near-Shoring nicht isolieren. Das
  Beschaffungsprotokoll stützt sich auf qualitative Aussagen in Geschäftsberichten 2025 und wurde vom
  Autor und von Claude geprüft; niemand außerhalb des Projekts hat den Neuheitsanspruch geprüft.
* Die Thesis ist ein Arbeitsentwurf, keine fertige Promotion. Siehe [`thesis/`](thesis/README.de.md).

## Schlussfolgerungen

1. **Was gilt.** Inditex ist deutlich ruhiger als der Temu-Eigentümer (3,0x in 2021-2024, 1,5x in ungesehenen Daten) und rund 40% weniger idiosynkratisch volatil als europäische Wettbewerber. Es überstand vier Runden immer strengerer Tests. Es ist weitgehend ein Unterschied zwischen Unternehmensarten: nur etwa 48% der Zara-Temu-Lücke sind Inditex-spezifisch.
2. **Was nicht gilt.** Die Geschichte, dass Near-Shoring in der spanischen Hochzeitssaison belohnt wird, scheitert: keine saisonale Renditeprämie in 16 Saisons, und der April-Volumenanstieg ist vor allem ein Dividendentermin.
3. **Was die Daten nicht sagen können.** Warum Inditex ruhig ist. Es ist der einzige große börsennotierte Near-Shoring-Händler, Near-Shoring lässt sich also nicht vom Rest des Unternehmens trennen.
4. **Wie weit man vertrauen darf.** Sechs Saisons erkennen nur Effekte über ~10,5% pro Saison gegen den IBEX, Nullergebnisse sind also schwache Evidenz; Beschaffungsprotokoll und Neuheitsanspruch hatten keine externe Prüfung.
5. **Was es klären würde.** Ein vorregistrierter Querschnitt von 30-50 börsennotierten Händlern mit dokumentiertem Beschaffungsmaß ([`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md)), nachdem eine externe Person den Anspruch gelesen hat. Der Fortschritt steht in [`KANBAN.md`](KANBAN.md).
6. **Was es wert ist.** Als neues Wissen wenig: Das Hauptergebnis ist beschreibend und nah an dem, was man erwartet, und die nächstliegende veröffentlichte Arbeit (Jain und Wu, 2023) verknüpft importbasierte Beschaffungsmaße bereits mit Renditen. Als Methodendemonstration ist es stark: vorregistriert, Runde für Runde eingegrenzt, Fehlschläge offengelegt, mit zwei nützlichen Nebenergebnissen: Eine Studie mit 30-50 Unternehmen kann keine 15%-Äquivalenzgrenze testen, und Unternehmen wählen Nähe, wenn das Risiko steigt.

Der Beitrag ist ein transparenter, reproduzierbarer Test einer Geschäftsgeschichte, kein Beweis über Near-Shoring.

MIT-Lizenz · Autor: Michael Arman Partovifar
