# AUTOMATION_CLOSURE_CONTRACT.md

**Objekt:** NEXUS_OMEGA_AXIOM_R52_FINAL_EXPERT_INTEGRATION_RETURN_MISTRAL_VIBE_R0
**Mandat:** EX-AUTOMATION — Automatisierung, Recovery und transaktionale Verarbeitung (Closure Order Abschnitt III)
**Bindung:** Arbeitszyklus Abschnitt IV — jeder Beitrag referenziert ein bestehendes Abschlussgate oder ein abgegrenztes R53-Ziel
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY — organisatorische Prinzipien und Laborevidenz, keine implementierte oder validierte CASCADE-Runtime (Order Abschnitt VI, ausdrücklich)

---

## 1. Prinzipien (Order Abschnitt VI) → R52_FINAL-Gates

| Prinzip | Anwendung | Gate-Bezug | Laborevidenz |
|---|---|---|---|
| Content Addressing | Originalartefakte (Closure Order, Delta Order, R5 Return, F0/F1 Return) ausschließlich über vollständige SHA-256-Identitäten referenzieren | P0.1 Source-Binding | `PARENT_INTEGRITY_CHECK.json` |
| Evidence Delta | 45,1 MB Returns nur bei bestätigten Identitäten wiederverwenden; Nutzübertragung sonst 0 B, Metadaten-Overhead bleibt | F0/F1-R1 | labexekutiert (Delta-Berechnung) |
| Idempotenz | Keine mehrfachen identischen Aufträge: K_task = SHA256(JCS{order, inputs, policy}) | alle Phasen | labexekutiert (Reorder→gleich, Policy-Änderung→neu) |
| Causal Binding | Jede Rückgabe an K_task und ihre tatsächlichen Eingaben binden | F1-R1, F2 | labexekutiert |
| Durable Receipt | ACK erst nach Byteprüfung + Manifestprüfung + Persistierung; Automation erzeugt niemals fremde ACKs | Übergabe Dispatch Pack | labexekutiert (Transfer-Zustandsmaschine) |
| Independent Oracle | Produzentenbericht ≠ unabhängige Prüfung; ohne Bytezugriff bleibt alles NOT_VERIFIED | P0.5 F2-Adjudikation | labexekutiert |
| Work Conserving | Unabhängig zulässige Aufgaben laufen trotz Teilblockern weiter | P0.1–P0.5 | labexekutiert (Waves) |

## 2. Work-conserving-Ausführung von P0.1–P0.5 (labexekutiert)

```text
Welle 1 (laufbar):  P0.1 Source-Binding, P0.2 Lint-Reparatur
Welle 1 (blockiert): P0.3 (← P0.1), P0.5 (← P0.2), P0.4 (← T18-Rohdaten-Custody)
Welle 2 (laufbar):  P0.1, P0.2, P0.3, P0.5
weiter blockiert:    P0.4 — ausschließlich durch fehlende Rohdaten-Custody
```

**Kernbefund:** Der historische T18-Pfad (P0.4) ist der einzige durch Evidenz-Custody
unbedingt blockierte Posten. Er darf den digitalen Reparaturpfad (P0.1→P0.3, P0.5)
nicht aufhalten — exakt die Absicht der Order („parallel vorbereiten, ohne
konkurrierende Source-Mutation"): beide Pfade teilen keine schreibenden Zustände;
ihre Ergebnisse werden erst in P0.5 (unabhängige F2-Adjudikation) zusammengeführt.

## 3. Trigger-Bindung nach Arbeitszyklus (Order Abschnitt IV)

| Auslöser | EX-AUTOMATION-Beitrag | Gate/R53-Ziel |
|---|---|---|
| Fehlgeschlagene Persistierung | Recovery-Journal (INTENT→Effekt→DONE), Idempotenz bei Wiederholung | F1-R1 digitale Reparatur |
| Redundante Artefaktübertragung | Evidence-Delta + Content-Addressed Wiederverwendung | F0/F1-R1, Dispatch |
| Neue APK-Version | Kausal gebundene Dokumentation (K_task, CCVM-Bezug bleibt R53-Vorbereitung) | F2, R53 |
| Ungeklärte DEX-Abweichung | Nicht EX-AUTOMATION (EX-ANDROID/EX-PHYS); Automation liefert nur die Beweiskette der Eingaben | F2 |

## 4. Grenzen

- Diese Prinzipien sind **kein** implementiertes oder validiertes CASCADE-System
  (Order Abschnitt VI, wörtlich übernommen).
- Keine neuen Software-/Runtime-Fragmente; alle Laborkörper sind synthetisch
  und in dieser Return als Evidenz gebunden.
- Keine Gerätevalidierung, keine Kalibrierung, keine Freigabeautomatik:
  `PHYSICAL ADMISSION = SEPARATE`, Operator-Gate bleibt menschlich.
