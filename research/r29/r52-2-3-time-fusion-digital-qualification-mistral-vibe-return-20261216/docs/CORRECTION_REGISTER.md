# CORRECTION_REGISTER — MISTRAL/VIBE · Append-only Selbstkorrektur zu E03 (R52_2_2)

**Anlass:** AXIOM-Adjudikation R52_2_2 (`COMPLETE_WITH_MATERIAL_CAVEATS`, Adjudikationspaket SHA-256 `fcf01c01…0c24`, NOT_IN_CUSTODY) korrigiert mehrere Befunde meines E03-Returns (PR #514). Dieses Register dokumentiert die Korrekturen append-only: der versiegelte E03-Return wird **nicht** geändert; Korrekturen gelten kumulativ mit ihm.

**Grundsatz:** TRUTH_AUTHORITY = NONE (meine Seite). AXIOM hat die Rohbytes (24.928 T18-Records) adjudiziert; meine Kustodie enthält nur Aggregate. Ein widerlegter Befund ist ein wissenschaftlich verwertbares Ergebnis.

| # | E03-Befund (PR #514) | AXIOM-Adjudikation | Meine Disposition |
|---|---|---|---|
| C1 | „OPPO max delay = 1.917.796 ms (~32 min)"; daraus H-B (deferred processing, Session-Teardown) und Befund „Aggregat-Inkonsistenz" | **WIDERLEGT — Einheitenfehler ×1.000.** Korrekt: max delay = **1917,796 ms ≈ 1,92 s** | **H-B ZURÜCKGEZOGEN.** Der Befund „Aggregat-Inkonsistenz" entfällt in dieser Form. Die Arbeits-Cap meiner Synthese (1917,8 ms) war zufällig auf korrekter Skala; fehlerhaft war allein die Interpretation (Faktor 1000). Restfrage (FIFO-Aufblähung des effektiven Delay-Medians in *meiner* Synthese, 1233 ms) bleibt ein Befund über die Synthese, nicht über OPPO. |
| C2 | Late-Drop-Zähler (E03-Labor) | „Implementierungsfehler festgestellt" | **BESTÄTIGT UND BEREITS BEHOBEN:** im finalen E03-Labor wurden zwei Zählerfehler gefunden und korrigiert (t0-keyed Zählung überdeckt Same-t0-Kollisionen → identitätsbasierte Zählung `(stream, seq)`; Tie-Kriterium `<=` → strikt `<`). Die sealierten E03-Ergebnisse stammen aus der korrigierten Version. |
| C3 | „A4 ≡ A2 bitgenau" als Argument für Fixed-lag Replay | „Nicht etabliert; Hauptlauf ohne Replay" | **AUSRICHTUNG:** A4 ≡ A2 bleibt gültiges Synthese-Laborergebnis (Positive-Kontrolle der Replay-Mechanik), etabliert aber **keine** operative Fixed-lag-Integration. AXIOMs Architekturentscheidung (Bounded Reorder zuerst qualifizieren) wird übernommen; A4 bleibt PREPARED. |
| C4 | A5-FAIL: Lag-Metrik insensitive, NIS sensitiv | (nicht widersprochen) | **UNVERÄNDERT GÜLTIG** als Refutationsergebnis. |
| C5 | Per-stream FIFO-Synthese: 0 within-stream / 159 cross-stream Reversals; 9 Gap-Outliers | (konsistent mit Adjudikation; ΔW_min,OPPO = 1,497686147 s von AXIOM auf Rohbytes reproduziert) | **UNVERÄNDERT** als Methoden-Verifikationsbasis; exakte OPPO-Werte bleiben AXIOM-Kustodie. |

**Für R52_2_3 bindende Konsequenzen:** (a) keine Mega-Tail-Annahmen in TIME/FUSION-Arbeitspaketen; (b) Late-Drop-Zählung nur identitätsbasiert; (c) Fixed-lag Replay nicht in den Implementierungspfad; (d) Bounded Reorder mit ΔW ≥ ΔW_min als Qualifikationskandidat.
