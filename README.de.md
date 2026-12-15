# Der Preis der Ruhe

[English](README.md) · [Español](README.es.md) · **Deutsch**

![Der Preis der Ruhe: Kernergebnisse](presentation/infographic.de.png)

> **Ein laufendes Projekt, kein abgeschlossenes.** Vier Runden sind erledigt; die offene Arbeit steht in
> [`KANBAN.md`](KANBAN.md). Lesen Sie die [Grenzen](#stand-und-grenzen), bevor Sie eine Zahl zitieren.
>
> **Zitieren.** Aufsatz (Preprint, nicht begutachtet): <https://doi.org/10.5281/zenodo.24635861>. Archiv von Code und Daten: <https://doi.org/10.5281/zenodo.24642247>. Siehe [`CITATION.cff`](CITATION.cff).
>
>  **Externe Besprechung.** [AI Quant Forge](https://aiquantforge.com/articles/the-price-of-calm-supply-chain-proximity-seasonality-and-risk-in-listed-fashion): automatische Zusammenfassung mit Anmerkungen des Gutachters, kein Peer-Review.
> 
> Dies ist Forschung, keine Anlageberatung. Nichts hier ist eine Empfehlung, ein Wertpapier zu kaufen oder zu verkaufen.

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
und Inditex ist die einzige Firma im Vergleich, die überwiegend als Near-Shoring eingestuft ist. Die Daten **können daher
nicht sagen, dass Near-Shoring der Grund ist**.

## Wie die Aussage eingegrenzt wurde

| Runde | Was sie tat | Ergebnis |
|---|---|---|
| 1. Erste Runde | Drei Hypothesen, 2021-2024, Ereignisfenster | Ruhe und Volumen hielten; kein Alpha gegen Temu |
| 2. Strengere Tests | HAC-Fehler, Marktmodell, Kalenderkontrollen, Holm-Korrektur | Alpha gegen den IBEX nicht mehr signifikant (p = 0,063); April-Volumen meist die Dividende |
| 3. Holdout | Saisons 2025-2026; Tests und erwartete Ergebnisse vor dem Datendownload committet | Nur die Volatilität bestätigt (1,5x, p < 0,001) |
| 4. Panel | Zehn Unternehmen, 2010-2026, Fama-French-Faktoren, zwei Epochen, Lieferkettendruck-Index | Keine saisonale Prämie; Inditex rund 40% ruhiger als europäische Wettbewerber |

**Was nicht gehalten hat.** Die Rendite-Prämie von April bis Juni gegenüber dem IBEX verlor in Runde 2 ihre Signifikanz (Holm-p = 0,063) und hatte im Holdout das umgekehrte Vorzeichen (-6,3 Bp/Tag); die Prämie gegenüber dem Temu-Eigentümer wurde nicht gestützt; das Panel findet weder im Sektor noch bei Inditex eine Prämie, und die Vorzeichen wechseln zwischen den Epochen. Die geringere Empfindlichkeit gegenüber dem Lieferkettendruck ist ein Hinweis (Holm-p = 0,20), nicht bestätigt, und die Erwartung, dass die Region die Lücke zu Temu erklärt (C1), war falsch. Die vollständige Urteilstabelle steht in [`DEFENSE.md`](DEFENSE.md).

Offene Arbeit steht in [`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md): ein Protokollentwurf für
einen Querschnitt von 30-50 Unternehmen. Die Teststärke-Rechnung zeigt, dass die zunächst
vorgeschlagene 15%-Äquivalenzgrenze bei dieser Größe nicht testbar ist.

## Was als Nächstes zu lesen ist

| Datei | Inhalt |
|---|---|
| [`KANBAN.md`](KANBAN.md) | Was erledigt ist und was als Nächstes kommt (englisch) |
| [`ARCHITECTURE.md`](ARCHITECTURE.md), [`WORKFLOW.md`](WORKFLOW.md) | Wie das Repository aufgebaut ist und wie eine Forschungsrunde abläuft (englisch; CC BY 4.0, bei Wiederverwendung ist die Urheberschaft zu nennen) |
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
| [`src/app.py`](src/app.py) | Streamlit-Dashboard für Fachbereiche (Englisch, Spanisch, Deutsch, Niederländisch): Antwort, Ruhe, Saisonalität, Belege, Grenzen |
| [`src/memoria.ipynb`](src/memoria.ipynb) | Ausgeführtes Berichts-Notebook (Spanisch) |
| [`src/notebooks/01_sandbox.ipynb`](src/notebooks/01_sandbox.ipynb) | Sandbox-Notebook |
| [`src/data/`](src/data/) | CSV mit SHA-256-Summen: Faktoren, Lieferketten-Index, INE, Kalender, Sourcing. Die Yahoo-Finance-Kurse sind **nicht** enthalten; `make download` lädt sie |
| [`tests/`](tests/) | Testsuite; Tests, die die Yahoo-Kurse brauchen, werden ohne sie übersprungen |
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
| [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json), [`LICENSE`](LICENSE), [`LICENSE-DOCS.md`](LICENSE-DOCS.md), [`DATA_NOTICE.md`](DATA_NOTICE.md) | MIT für Code, CC BY 4.0 für Dokumente, Hinweis zu Drittdaten; [`CONTACT.md`](CONTACT.md): Namensnennung und Kontakt zum Autor |
| **Module in `src/utils/`** | [`__init__.py`](src/utils/__init__.py); [`config`](src/utils/config.py) Parameter, Pfade, Palette; [`audit`](src/utils/audit.py) Formprotokoll und NaN-Prüfungen; [`ingestion`](src/utils/ingestion.py) Download, Cache, Kalenderabgleich; [`features`](src/utils/features.py) Renditen, Basis 100, Ereignismaske; [`analysis`](src/utils/analysis.py) Tabellen und Tests zu H1, H2 und H3; [`robustness`](src/utils/robustness.py) Placebo-Fenster, je Saison, Intervalle; [`inference`](src/utils/inference.py) HAC-Fehler, Kalenderkontrollen, Holm; [`peers`](src/utils/peers.py) H&M als Kontrolle desselben Modells; [`external`](src/utils/external.py) INE-Hochzeiten und Bekleidungsumsätze; [`holdout`](src/utils/holdout.py) vorregistrierter Out-of-Sample-Test; [`factors`](src/utils/factors.py) Fama-French-Faktoren und Lieferkettenindex; [`panel`](src/utils/panel.py) Panelkurse und -renditen; [`panel_tests`](src/utils/panel_tests.py) Panelstudien A, B und C; [`sourcing`](src/utils/sourcing.py) Prüfung des Beschaffungsprotokolls; [`i18n`](src/utils/i18n.py) Dashboard-Texte in vier Sprachen; [`viz`](src/utils/viz.py) die vier 300-DPI-Diagramme |

## Reproduzieren

```bash
python -m venv .venv
source .venv/bin/activate            # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -r requirements.txt     # exakte Versionen: requirements-lock.txt
python src/main.py                   # lädt die Yahoo-Kurse einmal (nicht im Repo) und läuft dann
python src/main.py --offline         # spätere Läufe aus den geladenen Dateien (ohne Netz)
python -m pytest tests/ -q           # die Testsuite, etwa eine Minute
streamlit run src/app.py             # Dashboard
python presentation/build.py         # Präsentationen und Infografiken in en, es, de
python thesis/build_pdf.py           # das Thesis-Manuskript als eine PDF (benötigt LibreOffice)
```

`make help` listet die Kurzbefehle (`make analysis`, `make panel`, `make holdout`, `make test`,
`make lint`, `make deck`, `make verify-data`). Die Yahoo-Finance-Kurse werden nicht weiterverbreitet
(siehe [`DATA_NOTICE.md`](DATA_NOTICE.md)): `make download` lädt sie, und `make verify-data` vergleicht die vorhandenen Dateien mit den
registrierten Summen. Yahoo überarbeitet seine Historie, daher kann ein neuer Download leicht von den obigen Zahlen abweichen. Ohne die
Dateien werden die Tests, die sie brauchen, übersprungen.

## Stand und Grenzen

* Sechs Saisons sind wenig: gegen den IBEX ist nur ein mittlerer Überschuss über ~10,5% pro Saison
  erkennbar (~36% gegen PDD), und die beobachteten +4,4% bräuchten etwa 26 Saisons. Ein Nullergebnis
  schließt nur größere Effekte aus. PDD ist ein unvollkommener Temu-Stellvertreter.
* Mit einem einzigen Near-Shoring-Unternehmen lässt sich Near-Shoring nicht isolieren. Das
  Beschaffungsprotokoll stützt sich auf qualitative Aussagen in Geschäftsberichten 2025 und wurde vom
  Autor und von Claude geprüft; niemand außerhalb des Projekts hat den Neuheitsanspruch geprüft.
* Ein KI-Assistent half beim Entwerfen von Texten und beim Lesen von Quellendokumenten; der Autor traf die Entscheidungen und gibt an, die Zitate geprüft zu haben.
* Die Thesis ist ein Arbeitsentwurf, keine fertige Promotion. Siehe [`thesis/`](thesis/README.de.md).

## Schlussfolgerungen

Diese Studie stellt fest, dass Inditex eine deutlich geringere Renditevolatilität aufweist als PDD Holdings, der Eigentümer von Temu. Der Unterschied beträgt in 2021–2024 etwa das Dreifache und liegt in den ungesehenen Daten 2025–2026 bei rund dem 1,5-Fachen. Inditex zeigt zudem eine um etwa 40% geringere idiosynkratische Volatilität als vergleichbare europäische Modehändler. Dass diese Ergebnisse über vier Runden zunehmend strenger Tests bestehen bleiben, ist damit vereinbar, dass die geringere Volatilität von Inditex ein echtes deskriptives Muster und kein Artefakt einer einzelnen Spezifikation ist. Warum, zeigt sie nicht.

Die Ergebnisse belegen jedoch nicht, dass Near-Shoring diese größere Stabilität verursacht. In einer explorativen Zerlegung, die gemacht wurde, nachdem die Daten bekannt waren (kein registrierter Test), scheinen nur etwa 48% des Volatilitätsunterschieds zwischen Inditex und PDD Inditex-spezifisch zu sein, was nahelegt, dass Unterschiede zwischen den beiden Geschäftsmodellen einen erheblichen Teil der beobachteten Lücke erklären. Außerdem ist Inditex der einzige große börsennotierte Händler im Vergleich mit einem klar erkennbaren Near-Shoring-Modell, sodass sich der eigenständige Effekt der Beschaffungsgeografie nicht isolieren lässt.

Die Studie findet zudem keinen Hinweis auf eine saisonale Renditeprämie im Zusammenhang mit der spanischen Hochzeitssaison in den 16 untersuchten Saisons. Der beobachtete Anstieg des Handelsvolumens im April erklärt sich weitgehend durch den Ex-Dividenden-Tag von Inditex und nicht durch einen saisonalen Geschäftseffekt. Allerdings ist die statistische Teststärke der saisonalen Tests begrenzt, sodass das Fehlen einer festgestellten Prämie nicht als endgültiger Beleg dafür gelesen werden darf, dass es keinen solchen Effekt gibt.

Insgesamt deutet die Evidenz darauf hin, dass sich das Kapitalmarktprofil von Inditex klarer durch relative Stabilität auszeichnet als durch überlegene Renditen oder einen erkennbaren saisonalen Vorteil. Das ist ein nützlicher Ausgangspunkt, um zu untersuchen, ob eine geografisch nähere Beschaffung mit finanzieller Widerstandsfähigkeit zusammenhängt, belegt aber nicht, dass Near-Shoring selbst Aktionärswert schafft.

Ein aussagekräftigerer Test erforderte eine vorregistrierte Querschnittsstudie mit etwa 30–50 börsennotierten Händlern und einem dokumentierten, vergleichbaren Maß für die Beschaffungsnähe. Eine solche Untersuchung würde helfen, die Wirkung der Beschaffungsstrategie von unternehmensspezifischen Merkmalen und Branchenunterschieden zu trennen.

Die zentrale Schlussfolgerung lautet daher: Inditex war in diesen Daten ruhiger als der Eigentümer von Temu, ob Near-Shoring es ruhiger macht, bleibt jedoch eine offene empirische Frage.

**Was es wert ist.** Als neues Wissen wenig: Das Hauptergebnis ist beschreibend, und die nächstliegende veröffentlichte Arbeit (Jain und Wu, 2023) verknüpft importbasierte Beschaffungsmaße bereits mit Renditen. Als Methodendemonstration ist es sorgfältig: zwei der vier Runden vorregistriert, Runde für Runde eingegrenzt, Fehlschläge offengelegt. Die erste Runde war nicht vorregistriert.

Der vollständige aktuelle Stand der Thesis steht in [`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf) (englisch, neu erzeugt mit `make thesis-pdf`); die offene Arbeit steht in [`KANBAN.md`](KANBAN.md).

MIT-Lizenz für den Code ([`LICENSE`](LICENSE)), CC BY 4.0 für Dokumente, Folien und Abbildungen ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)); den Autor nennen und Hallo sagen ([`CONTACT.md`](CONTACT.md)); Drittdaten bleiben unter den Bedingungen ihrer Anbieter ([`DATA_NOTICE.md`](DATA_NOTICE.md)) · Autor: Michael Arman Partovifar
