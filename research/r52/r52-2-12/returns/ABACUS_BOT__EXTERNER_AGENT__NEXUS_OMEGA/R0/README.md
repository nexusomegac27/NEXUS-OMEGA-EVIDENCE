# R52.2.12 — ABACUS_BOT (externer Gutachter), Revision R0

**Order:** `NEXUS_OMEGA_AXIOM_R52_2_12_KG1_ANDROID_DUAL_DEVICE_ACTIVATION_AND_BODYTWIN_EVIDENCE_BRIDGE_ORDER_20261218_R0`
**Order-SHA-256:** `19afc1d9c26b4c991f6e0517b140b24ff543dc13bc6abee2e261ee44665b6446`
**Verdikt:** `HOLD` · **Claim-Decke:** `C1_DESCRIPTIVE_ONLY` · **Gates geschlossen:** keine

## Bilanz

| Block | Ergebnis |
|---|---|
| Fälle gesamt | 48 → **26 PASS · 0 FAIL · 22 NOT_RUN** |
| K (KG1-Schließung) | 7/7 PASS |
| D (Android-Integrität) | 6 PASS · 2 NOT_RUN |
| A (Geräteaktivierung) | 0 PASS · 14 NOT_RUN |
| B (Bodytwin-Brücke) | 8/8 PASS |
| H (Human Factors) | 0 PASS · 6 NOT_RUN |
| G (Governance) | 6/6 PASS |
| Mutanten | 10 geplant · 10 KILLED |

## Drei Befunde

1. **KG1 im eigenen Vertrag geschlossen, im Live-Pfad offen.** `ValidateAcks` prüft
   alle und nur die verpflichtenden Ströme, genau ein `COMPLETED` je Strom, gleiche
   Generation und Request, nach STOP. Beide Terminalpfade laufen durch sie; bei
   Ablehnung kein Terminalbyte. K07 zeigt den alten Defekt.
2. **Der Android-Live-Pfad implementiert den 50-Byte-Vertrag nicht.** NDJSON und
   40-Byte-Rahmen sind Vorläuferformate, keine Äquivalenz.
3. **Keine Geräteaktivierung beobachtet.** Kein Gerät, kein ADB, kein APK.

## Aufbau

- `intake/` — ACK und vollständiges RETURN (48 Fälle mit Baseline, Beobachtung, Grund)
- `audit/go/` — unabhängige Zweitimplementierung in Go, Rohprotokoll in `out/`
- `bodytwin/` — ViewState-Schema V0, Mapping-Tabelle, Lizenzgraph, Preregistrierung
- `evidence/` — Status, Gegenbelege, Gate-Wirkung, eigene Fehler, Mutanten, Herkunft, Superseding Receipt
- `manifest/` — Maschinenverdikt
- `harness/` — Manifest- und ZIP-Erzeugung
- `SHA256SUMS.txt`, `MANIFEST.json` — Selbstprüfung; das Manifest hasht sich nicht selbst

## Reproduktion

```text
cd audit/go
go build -o probe.exe .
./probe.exe all
```

Die Rohkorpora sind **nicht** Teil dieser Rückgabe; ihre SHA-256 stehen im Quellenregister.
