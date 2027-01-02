# CURIOSITY_MICRO_FW_v0.4 — messbarer Referenz-Prototyp

Asynchroner Diagnostik-Wächter für NEXUS OMEGA / AXIOM (`R52_20_2_R4`-Kanon): ein endlicher, deterministischer, fail-closed Erkundungs-Gate mit Append-Only-Quittung.

**Claim-Ceiling: `C1_IMPLEMENTATION_PROTOTYPE`** — der Prototyp läuft in einer synthetischen Testumgebung und erfüllt die definierten Messkriterien (M1–M9). Er ist **keine** Produktionskomponente, **kein** Gate-Eingriff und macht **keine** Wirksamkeitsaussage.

## Was ist drin

```text
CURIOSITY_MICRO_FW_v0.4/
├── measure.py                 # Tests + Fixtures ausführen → quantitativer Report (M1–M9)
├── measure.sh                 # Wrapper
├── REPORT.md / REPORT.json    # belegter Messlauf
├── GEEP_BECE_SPEC_v0.3.md     # Architektur- & Symbiose-Spezifikation + Contract-Tensions
└── curiosity_fw/
    ├── gate_contract.yaml     # verbindlicher Gate-Contract v0.4 inkl. epistemic_compass (parsebar, ohne YAML-Dep)
    ├── contract_loader.py     # minimaler stdlib-Loader (fail-closed)
    ├── state_machine.py       # Referenz-Guard: 7 Zustände, 3 Senken, 0 freie Ausgänge
    ├── budget_guard.py        # EFE-/Cost-Guard + DRAIN_TIMEOUT-Hard-Abort
    ├── anti_noisy_tv.py       # Stall-Zyklus-Zähler (Readback-Hash + ΔU-Evidenz)
    ├── falsification.py       # Falsifikationskriterium-Validator
    ├── witness.py             # MATCH/MISMATCH/UNKNOWN + CX1/CX2 (kein GREEN ohne Bestätigung)
    ├── ledger_adapter.py      # Append-Only-JSONL + sha256-Kette, fail-closed
    ├── pipeline.py            # Antrag → Gate → Entscheidung → Ledger-Quittung
    ├── fixtures/              # 4 Pathologie-Fixtures (synthetisch, deterministisch)
    └── tests/                 # 6 Suiten, 51 Tests (unittest, Stdlib)
```

## Schnellstart

```bash
# aus diesem Verzeichnis:
python3 measure.py        # oder: ./measure.sh
```

Erwartete Ausgabe: `Unit-Tests: 77 ausgefuehrt, 0 Fehler, gruen=True`, alle 4 Fixtures `all_ok=True`, M1–M9 `JA`, `overall_ok=True`. Der maschinenlesbare Report liegt in `REPORT.json`.

## Testausführung separat

```bash
python3 -m unittest discover -s curiosity_fw/tests -t . -v
```

## Report lesen

`REPORT.md` enthält: Metrik-Tabelle (M1–M9) mit Werten und Zielerreichung, Testbestand, Fixture-Ergebnisse, bekannte Grenzen (inkl. Ledger-Tail-Grenze), GAP-Liste und die verbindlichen Anti-Ansprüche. Jede Zahl ist aus dem Messlauf reproduzierbar.

## Voraussetzungen

- Python ≥ 3.11 (entwickelt auf 3.12)
- Keine externen Pakete, kein Netzwerk, keine DB, kein Android/ADB — bewusst nur Standardbibliothek
- Schreibrecht für eine temporäre JSONL-Datei während des Messlaufs (Fixtures schreiben in ein `tempfile`-Verzeichnis)

## Ausdrücklich nicht enthalten

Kein Live-IMU-Pfad-Zugriff, kein Hostinger-Write, kein PR-Merge, kein R32-Promotion-Pfad, keine Produktionsintegration (VC61), keine Zeitstempel im Ledger (Determinismus). Details: `GEEP_BECE_SPEC_v0.3.md` und `REPORT.md` (Abschnitt 4/5).
