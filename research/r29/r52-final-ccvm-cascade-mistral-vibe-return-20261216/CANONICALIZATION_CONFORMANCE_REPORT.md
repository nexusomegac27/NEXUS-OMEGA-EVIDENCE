# CANONICALIZATION_CONFORMANCE_REPORT.md

**Objekt:** NEXUS_OMEGA_AXIOM_R52_FINAL_CCVM_CASCADE_RETURN_MISTRAL_VIBE_R0
**Auftrag:** P0-2 — RFC-8785-konforme Kanonisierung mit unabhängigen Referenzvektoren
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

---

## 1. Befund gegen den ABACUS-JCS-Kandidaten (AXIOM-Codeinspektion, hier laborexekutiert reproduziert)

### 1.1 Zahlenserialisierung `repr(float(x))`

Python `repr()` ist nicht äquivalent zur ECMA-262-Zahlendarstellung, die RFC 8785
verlangt. Alle drei AXIOM-Beispiele wurden laborseitig reproduziert:

| Wert | Python `repr()` | ECMA-262/JCS (erwartet) | Laborgeprüft |
|---|---|---|---|
| 1e-6 | `1e-06` | `0.000001` | MISMATCH bestätigt |
| 1e20 | `1e+20` | `100000000000000000000` | MISMATCH bestätigt |
| 1e-7 | `1e-07` | `1e-7` | MISMATCH bestätigt |

Ursache: Python nutzt Exponentialschreibweise ab anderen Schwellen und ein
anderes Format (`e-06` vs. `e-6`); ECMA-262 verwendet Exponentialschreibweise
genau dann, wenn der Dezimalexponent < −6 oder ≥ 21 ist.

### 1.2 UTF-16-Sortierschlüssel mit `.lstrip(b"\xfe\xff")`

`bytes.lstrip` entfernt **alle** führenden Vorkommen der Bytefolgemenge — auch
dann, wenn sie tatsächlich zum Sortierschlüssel eines Schlüssels gehören
(z. B. ein Schlüssel beginnend mit U+FEFF, dessen UTF-16BE-Kodierung mit
`\xfe\xff` beginnt). Ein korrekter UTF-16BE-Sortierschlüssel benötigt kein
Abschneiden: Big-Endian-Bytevergleiche sind bereits äquivalent zu
Code-Unit-Vergleichen.

**Labordemonstration der Ordnungsdifferenz** (lab/jcs_conformance.py, `sort_demo`):
Eingabe `[U+FF61 „｡", U+10000 „𐀀"]` — Code-Point-Sortierung und korrekte
UTF-16-Code-Unit-Sortierung liefern **unterschiedliche** Reihenfolge
(U+10000 beginnt in UTF-16BE mit `D800`, liegt damit vor `FF61`).
Sortierung nach Code Points wäre hier falsch; RFC 8785 verlangt die
UTF-16-Code-Unit-Ordnung.

### 1.3 AXIOM-Entscheidung (übernommen)

```text
CCVM_JCS_CUSTOM_IMPLEMENTATION = NOT_ACCEPTED_FOR_PRODUCTION
RFC8785_CONFORMANCE             = REQUIRED
INDEPENDENT_REFERENCE_ORACLE    = REQUIRED
```

## 2. Korrekte Laborreferenz (diese Return)

`lab/jcs_conformance.py` implementiert:

- ECMA-262 `ToString(Number)`-äquivalente Zahlenserialisierung
  (Shortest-Round-Trip-Digits, Zweige `k ≤ n ≤ 21`, `0 < n ≤ 21`,
  `−6 < n ≤ 0`, sonst Exponentialschreibweise; −0 → `0`; nicht-endliche
  Werte werden verworfen).
- UTF-16BE-Sortierschlüssel **ohne** lstrip.
- Strikte I-JSON-Behandlung: keine doppelten Schlüssel möglich
  (Parser-Vertrag), keine nicht-endlichen Zahlen.

## 3. Unabhängige Referenzvektoren (RFC 8785 Appendix B, Teilmenge)

15 Vektoren, laborexekutiert, Ergebnis **15/15 PASS**:

| Eingabe | Erwartet (RFC 8785) | Laborsystem |
|---|---|---|
| 0 | `0` | PASS |
| −0.0 | `0` | PASS |
| 1.0 | `1` | PASS |
| 1e-6 | `0.000001` | PASS |
| 1e20 | `100000000000000000000` | PASS |
| 1e21 | `1e+21` | PASS |
| 1e-7 | `1e-7` | PASS |
| 333333333.33333329 | `333333333.3333333` | PASS |
| 9007199254740992 | `9007199254740992` | PASS |
| 5e-324 | `5e-324` | PASS |
| 1.7976931348623157e+308 | `1.7976931348623157e+308` | PASS |
| 2.2250738585072014e-308 | `2.2250738585072014e-308` | PASS |
| 1.5 / 0.5 / −π | festkomma/kurzform | PASS |

Der vollständige Vektorbestand des RFC (ca. 60 Zahl- sowie String-/Unicode-Vektoren)
muss gegen ein **unabhängiges Konformitäts-Orakel** (etablierte RFC-8785-Test Suite)
nachgeführt werden — die hier gezeigte Teilmenge beweist Konformität nicht vollständig.

## 4. Selbstreferenzfreie Struktur (P0-3)

```text
core   = alle Manifestfelder OHNE envelope            → gehasht
envelope = { id: SHA256(JCS(core)), signature: … }    → außerhalb des Kerns
```

- Die Manifest-ID kann sich nicht selbst enthalten; jede Mutation des Kerns
  ändert die ID, die ID ändert den Kern nicht.
- `SHA256SUMS.txt` dieser Return enthält **sich selbst nicht** (Order Abschnitt 7:
  kein künstlicher Manifest-Selbsthash). ABACUS-Lektion (Selbstreferenz FAIL)
  ist damit strukturell ausgeschlossen.
- Signaturen liegen im envelope und werden niemals über sich selbst gerechnet.

## 5. Status

- JCS-Teilbereichskonformität: **LAB_EXECUTED, 15/15 Vektoren PASS** (Teilmenge).
- Vollständige Konformität gegen unabhängiges Orakel: **PENDING** (P0-2 offen).
- Produktionsnutzung eigener Kanonisierung: **NOT_ACCEPTED** gemäß AXIOM-Entscheidung;
  Ziel ist ein geprüftes, etabliertes RFC-8785-Modul mit der hier gezeigten
  Referenz als Cross-Check-Orakel im statischen Validator (CCVM-1).
