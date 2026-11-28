# Beschaffungs-Belegprotokoll

Die Panelstudie ordnet jedes europäische Unternehmen danach ein, wo es seine Kleidung herstellt (`PREREGISTRATION_PANEL.md`, Abschnitt 3): Inditex Near-Shoring; H&M, Next und die Muttergesellschaft von Primark asiendominiert; Zalando und ASOS Online-Plattformen. Dieses Protokoll enthält den **Primärquellenbeleg** je Klasse, damit sich eine Aussage in einer Minute prüfen lässt.

**Stand.** Zehn von zwölf Zeilen enthalten ein wörtliches Zitat, eine PDF-Seite und Daten aus den Geschäftsberichten 2025. Claude hat sie im Kontext gelesen und der Autor hat sie anschließend geprüft (das Feld `reviewer` sagt es); niemand außerhalb des Projekts hat sie überprüft. ASOS ist `disputed` (bewertet `mixed`), und die Nähe-Zeilen von Primark und Zalando stehen noch auf `todo`. Kein Bericht nennt einen regionalen Prozentsatz.

## Regeln

1. Kurz zitieren (höchstens 300 Zeichen) oder eine Zahl mit Einheit und Geschäftsjahr angeben.
2. Quellentyp, Titel, URL, Seite, Veröffentlichungsdatum und das eigene Abrufdatum erfassen; den Prüfer nennen.
3. Bei `proximity_share`-Zeilen `assessed_class` setzen: `near-shored` (50% oder mehr der Produktion in Europa, der Türkei und Nordafrika), `mixed` (20% bis unter 50%), `asia-dominant` (unter 20%) oder `platform-not-applicable`. Gibt es nur qualitativen Text, ohne erfundene Zahl einordnen.
4. Widerspricht der Beleg `current_assumption`, die Zeile `disputed` setzen, die Annahme nicht ändern und eine Abweichung in `PREREGISTRATION_PANEL.md`, Abschnitt 13, festhalten.
5. `make sourcing` ausführen. `make sourcing-strict` schlägt fehl, bis jede Zeile `verified` ist.

## Spalten

| Spalte | Bedeutung |
|---|---|
| `ticker`, `firm`, `claim_type`, `claim_to_verify` | Vorausgefüllt: eine Zeile je Unternehmen und Aussage |
| `current_assumption` | Die im Vorregistrierungsdokument festgelegte Klasse; nie ändern |
| `status` | `todo`, `verified`, `disputed`; nach prüfung der quelle gesetzt |
| `assessed_class` | Ihre Lesart des Belegs (nur `proximity_share`-Zeilen) |
| `value`, `unit`, `period` | Eine Zahl, etwa ein Anteil, mit Einheit und Geschäftsjahr |
| `source_type`, `source_title`, `source_url`, `page_or_section` | Wo genau der Beleg steht |
| `publication_date`, `access_date` | ISO-Daten; Abruf darf nicht vor der Veröffentlichung liegen |
| `quote` | Kurzer wörtlicher Text |
| `reviewer`, `notes` | Wer geprüft hat und was der nächste Leser wissen sollte |
