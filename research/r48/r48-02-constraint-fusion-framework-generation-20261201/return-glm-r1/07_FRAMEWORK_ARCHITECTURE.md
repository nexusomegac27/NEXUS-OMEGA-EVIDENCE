# 07 FRAMEWORK ARCHITECTURE (NEXUS-EFG V0.1, GLM R1 Umsetzung)

## Rollen (Order: A minimal, B artefakt-symbiotisch, C gegenarchitektur)
- Lane A (minimal): rein analytischer Pruefkern (Intervall-/Envelope-Logik). 1 Modulaufruf pro Aufgabe. Deckt Defektklassen mathematischer Natur ab; visuelle Klassen sind fuer A ausdruecklich NOT_APPLICABLE (typisiert, kein Still).
- Lane B (kandidat, artefakt-symbiotisch): Szene -> SVG-Fixture (lokal, inerter Code, keine aktiven Inhalte) -> unabhaengiger 3-Ebenen-Auditor (MATH/SEMANTIC/DISPLAY, Konjunktion). 3 Modulaufrufe pro Aufgabe. 9 AXIOM-Mutationen als Pruefkoerper.
- Lane C (gegenarchitektur, Ablation): wie B, aber der Auditor vertraut den vom Renderer selbst gesetzten Flags. Reproduziert das Otto/Sonnet-Muster: 9/9 Fehlannahmen (0/9 erkannt). Zeigt, dass genau die Audit-Ebene den Unterschied macht.

## Pruefebenen (NEXUS-VIS V0.2)
1. DISPLAY: SVG-Text ohne aktive Inhalte/externe Referenzen, geforderte Markierungen vorhanden (Massstab, UNKNOWN, Einheitenlabel), doppelte IDs erkannt.
2. SEMANTIC: Szenenvergleich Element fuer Element inklusive Provenienz-IDs, EXTRA_ELEMENT ohne Herkunft wird abgelehnt, doppelte Szenen-IDs abgelehnt.
3. MATH: numerische Huellen (Amplitude, Mittelpunkt, Halbachsen, Lueckenposition) gegen zustandsbasierte Sollwerte.

Verdict = Konjunktion aller drei Ebenen UND unabhaengig von caller-gesetzten Flags (Defektklasse 6).

## Provenienz (Platzhalterrecht V0.1)
- Rahmungs-IDs L0:PIECE:[lo:hi] statt Byteverkettung; Duplikate per ID-Menge; Konflikte typisiert.
- RO-Crate-artige Packung als Alternative zum blockierten W3C-PROV-Standard (RESOLVED_ALTERNATIVE_VERIFIED).

## Artefakt-Symbiose
- EFG-Loop: Anhang (Auftrag) -> Runner (30 Designs) -> Fixtures -> Auditor -> Ledger -> Seal. CWL/RO-Crate-Denken wird als Struktur hinter 08/10/11 sichtbar, ohne externe Laufzeit.

## Datafluss
- 12_RUNNER.js (Teile 1-6) -> main_r48_2({env}) -> {record, checks, suites} -> 10/11/99/16.
- Zwei Laeufe muessen byte-identisch sein (F-08); Run-Hash ueber JSON.stringify({record, checks}).
