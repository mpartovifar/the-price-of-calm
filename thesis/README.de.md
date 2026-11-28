# Thesis-Manuskript (Arbeitsentwurf)

**Der Preis der Ruhe: Lieferkettennähe, Saisonalität und Risiko im börsennotierten Modehandel. Ein vorregistrierter Test einer Geschäftsgeschichte.**

| Datei | Kapitel |
|---|---|
| [00_abstract.md](00_abstract.md) | Zusammenfassung |
| [01_introduction.md](01_introduction.md) | 1. Einleitung |
| [02_literature_review.md](02_literature_review.md) | 2. Literatur und Einordnung |
| [03_research_design.md](03_research_design.md) | 3. Forschungsdesign und Identifikation |
| [04_data_and_methods.md](04_data_and_methods.md) | 4. Daten und Methoden |
| [05_results_case_study.md](05_results_case_study.md) | 5. Ergebnisse I: der Fall Zara-Temu, von v1 bis Holdout |
| [06_results_panel.md](06_results_panel.md) | 6. Ergebnisse II: das vorregistrierte Panel |
| [07_discussion.md](07_discussion.md) | 7. Diskussion und Grenzen |
| [08_conclusion.md](08_conclusion.md) | 8. Schlussfolgerung |
| [09_appendix.md](09_appendix.md) | Anhang: Reproduzierbarkeit und Vorregistrierungsspur |
| [The_Price_of_Calm_thesis.pdf](The_Price_of_Calm_thesis.pdf) | Alle Kapitel als eine PDF (`make thesis-pdf`) |
| [references.md](references.md), [references.bib](references.bib) | Literaturverzeichnis, mit Prüfstatus jedes Eintrags |
| [proposal/](proposal/PROPOSAL.md) | Vorschlagsordner: [Vorschlag](proposal/PROPOSAL.md), [Neuheitsprüfung](proposal/NOVELTY_CHECK.md), [Literaturnotizen](proposal/LITERATURE_NOTES.md), [angenommene Entscheidungen](proposal/DECISIONS.md), [Entwurf der Stichprobenliste](proposal/SAMPLE_LIST_DRAFT.md) (englisch) |

## Was dieser Entwurf ist

Eine vollständige, ehrliche Darstellung dessen, was das Projekt **gefunden** hat, jede Zahl auf eine eingecheckte Tabelle zurückführbar. Es ist **keine** fertige Doktorarbeit. Was nur der Autor noch tun kann:

1. **Die Literaturprüfung abschließen.** Alle Einträge sind mit Crossref oder dem Verlag abgeglichen, außer den vier in `references.md` als manuell markierten (Holm, MacKinlay, Politis und Romano, French-Datenbibliothek); ein kostenloses JSTOR-Konto oder ein Bibliothekskatalog klärt sie. Danach jede zitierte Arbeit lesen und prüfen, ob sie die Aussage stützt. Fünf Papiere hinter Bezahlschranken sind in Abschnitt 2.4 als ungelesen genannt und stützen keine Aussage.
2. **Den Neuheitsanspruch von jemandem außerhalb des Projekts lesen lassen** (Kapitel 1 formuliert ihn bescheiden).
3. **Die Erweiterung des Umfangs entscheiden** (Abschnitt 7.4): ein Querschnitt von 30-50 Unternehmen, ein glaubwürdiges natürliches Experiment, eine Theorie, warum Nähe für das Aktienrisiko zählt. Ein Protokollentwurf liegt in `../PREREGISTRATION_V4.md`.
4. **Die Beschaffungsbelege vervollständigen** in `../src/data/sourcing/` (10 von 12 Zeilen gefüllt, maschinell und vom Autor geprüft; die Nähe-Zeilen von Primark und Zalando sind offen). `make sourcing` prüft sie.

Alles andere lässt sich aus dem Repository neu erzeugen: `make analysis`, `make holdout`, `make panel`, `make test`.
