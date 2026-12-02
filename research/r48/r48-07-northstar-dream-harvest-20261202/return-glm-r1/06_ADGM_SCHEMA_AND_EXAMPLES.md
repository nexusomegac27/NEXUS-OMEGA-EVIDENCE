# R48-07 ADGM SCHEMA AND EXAMPLES (Lane GLM R1)

Datum: 2026-12-02. ADGM = Automated Documented Thought Modules. Version V0.1, deskriptives Schema, keine Norm.

## ADGM-HARVEST-Schema (10 Pflichtfelder + Provenienz = 11 Felder, HV03)

| # | Feld | Typ | Pflicht | Bedeutung |
|---|------|-----|---------|-----------|
| 1 | entry_id | string (stabil) | ja | eindeutige Kandidaten-ID |
| 2 | created_utc | ISO-8601 | ja | Erzeugungszeitpunkt |
| 3 | source_url | string oder null | ja | Herkunft (null = Lane-synthetisch) |
| 4 | credibility | int 0-5 | ja | Werkzeug-Skala, siehe 04 |
| 5 | claim_text | string | ja | Kernaussage, maximal ein Satz |
| 6 | claim_class | enum: OBSERVATION / DESIGN / METRIC / GAP | ja | Art des Eintrags |
| 7 | evidence_level | enum: C0-CONTACT / C1-DESCRIPTIVE / C2-MEASURED / C3-INDEPENDENT | ja | Anspruchsniveau |
| 8 | refutation_target | string oder null | ja | widerlegbare Erwartung, wenn vorhanden |
| 9 | status | enum: OPEN / ACCEPTED_CANDIDATE / REJECTED / SUPERSEDED | ja | Lebenszyklus |
| 10 | rejection_reason | enum: DUPLICATE_KEY / DUPLICATE_CONTENT / INVALID_MANIFEST / BUDGET_EXCEEDED / CONFLICT_UNRESOLVED / CREDIBILITY_TOO_LOW | bedingt | nur bei REJECTED |
| 11 | provenance | object | ja (erweitert) | erzeugende Runde, Seed, Runner-SHA, Parent-Run-SHA |

## Drift-Taxonomie D0-D6 (DR08)

| Stufe | Name | Bedeutung |
|-------|------|-----------|
| D0 | NONE | keine messbare Abweichung |
| D1 | NOISE | innerhalb Rauschen (SD = ARW * sqrt(T)) |
| D2 | BIAS_SMALL | systematisch, aber unter Detektionsschwelle (12 Grad) |
| D3 | BIAS_DETECTABLE | oberhalb Schwelle, Gate wuerde anlegen |
| D4 | DRIFT_GROWING | Bias wachsend ueber Fenster |
| D5 | STRUCTURE_BREAK | Strukturbruch (Determinanten-Property SM04 verletzt) |
| D6 | SOURCE_BREAK | Provenienz-Kette gebrochen (HV06 verletzt) |

Jede beobachtete Abweichung wird genau einer Stufe zugeordnet; Zuordnung ist deterministisch aus den Messgroessen ableitbar.

## Beispiel 1: gueltiger Harvest-Eintrag

```json
{
  "entry_id": "HV-480701-CF01",
  "created_utc": "2026-12-02T00:00:00Z",
  "source_url": null,
  "credibility": 4,
  "claim_text": "Schwach-Signal-Fusion erhoeht Genauigkeit um +21.82 pp bei Seed 480720.",
  "claim_class": "METRIC",
  "evidence_level": "C1-DESCRIPTIVE",
  "refutation_target": "Delta <= 0 pp bei Replikation mit gleichem Seed",
  "status": "ACCEPTED_CANDIDATE",
  "provenance": { "round": "R48-07", "seed": 480720, "runner_sha": "FILE_SHA_08", "parent_run_sha": "ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7" }
}
```

## Beispiel 2: abgelehnter Eintrag (Duplikat, content-level, vgl. W13)

```json
{
  "entry_id": "HV-480701-BT08-DUP",
  "status": "REJECTED",
  "rejection_reason": "DUPLICATE_KEY",
  "note": "content-level-Duplikat wird vom R48-6-Guard NICHT erkannt (Defekt, W13); Ablehnung geschieht hier auf Lane-Ebene, nicht durch den Guard."
}
```

## Beispiel 3: invalid Manifest (W15-Anker)

Ein Manifest-Eintrag ohne Feld 5 (claim_text) ist nach Schema invalid; die R48-6-Guard-Klasse speichert ihn dennoch (W15-Reproduktion). Das Schema selbst lehnt ab, der Guard nicht: genau diese Luecke motiviert die ADGM-Validierungsschicht vor der Guard-Schicht.
