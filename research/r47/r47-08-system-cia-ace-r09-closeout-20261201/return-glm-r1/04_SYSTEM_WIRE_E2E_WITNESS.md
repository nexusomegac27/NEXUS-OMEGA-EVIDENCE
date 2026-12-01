# 04_SYSTEM_WIRE_E2E_WITNESS — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

SYS08-01..12 (12/12 PASS). Ausführungsklasse: **SYNTHETIC_IN_PROCESS** (transaktionaler Journal-Store + in-process Loopback). Echte HTTP-Transporte und echte SQLite-Datenbank: **NOT_RUN** (Sandbox ohne Sockets und DB-Engine; gemäß Order ausdrücklich als NOT_RUN auszuweisen, nicht als Erfolg zu verkaufen).

## SYS08-01 — E2E-Positivdurchlauf mit tatsächlichem Zustandseffekt

Pipeline: INGRESS → STRICT_WIRE → CUSTODY_STORE (content-addressed, sha256 der Rohbytes) → (QUARANTINE) → EVALUATOR → DECISION → SEPARATE_AUTHZ (Effektzeit-Prüfung) → ATOMIC_EFFECT (Journal + atomare Anwendung) → INDEPENDENT_READBACK. Der Readback liest den Registry-Zustand aus den gespeicherten Objekten, nicht aus Produzentenvariablen: `adopted:true` mit Objektbindung. Log: strict_wire:ACCEPT → custody:sha256:0cd9… → evaluator:SCIENTIFIC_ACCEPT → decision:APPROVE_SCIENCE → authz_at_effect:GRANT → effect:committed.

## SYS08-02 — Strikte Roh-Parser-Validierung (6 Negative, alle getypt)

| Fall | Befund |
| --- | --- |
| DUPLICATE_KEY (`"object"` zweimal) | DENY: `DUPLICATE_KEY:object` (Raw-Tokenizer; JSON.parse selbst behält still den letzten Wert — Mutantenbefund bestätigt) |
| ESCAPED_ALIAS (`"obj\u0065ct"`) | DENY: `ESCAPED_UNICODE_KEY` (Kanonisierungsumgehung erkannt) |
| NaN-Token | DENY: `JSON_PARSE_FAIL` (getypt) |
| 9007199254740993 | DENY: `UNSAFE_INTEGER:a` |
| 1e999 | DENY: `NONFINITE_NUMBER:a` |
| UNKNOWN_SCHEMA | DENY: `UNKNOWN_SCHEMA:OTHER-SCHEMA` |
| Positivkontrolle (gültiges Wire) | ACCEPT |

## SYS08-03..04 — Manifesten, Ceilings, Quarantäne

Manifestgröße/-SHA wird aus den tatsächlichen Bytes nachgerechnet; empty/partial/wrong-SHA/wrong-size je getypt DENY. C2_REPLICATED → `CLAIM_OVER_CEILING_C2` DENY; all-NOT_RUN-Prüfvertrag → `ALL_NOT_RUN_ACTIVE_ADMISSION_DENY`; legitime unvollständige Forschungseingänge werden unter QUARANTINE erhalten (kein Verlust, kein Effekt).

## SYS08-05..09 — Idempotenz, Nebenläufigkeit, Crash, Restart, Rollback

- **05 Receipt-Erhaltung:** gleiche ID + gleicher Payload → kein zweiter Effekt (Fence unverändert); distinct IDs + gleicher Wert → gültiger neuer Effekt; gleiche ID + geänderter Payload → getypter Konflikt, Original-Receipt erhalten.
- **06 Lease/Fence/Budget:** veralteter Fence → STALE_FENCE; neuerer Fence committed; Ops-Budget durchgesetzt (BUDGET_EXCEEDED).
- **07 Crash-Injektion:** Crash vor Commit → kein Journal-Eintrag, kein Effekt; Crash nach Journal → Effekt durable, ACK verloren → UNKNOWN, Auflösung ausschließlich durch unabhängigen Readback, kein Auto-Retry.
- **08 Restart:** deterministisches Journal-Replay rekonstruiert den Zustand exakt (Objektmenge identisch).
- **09 Rollback:** dreimaliger Rollback aus unveränderlichen Originalbytes jeweils byte-exakt; veralteter CAS-Zugriff abgelehnt.

## SYS08-10..12 — Autorisierung, Gate-Trennung, Projektion

- **10 Effektzeit-Autorisierung** (inkl. R05/R06-AB-Regressionen): WRONG_SUBJECT/WRONG_ACTION/EPOCH_MISMATCH/EXPIRED/REVOKED_BETWEEN_CHECK_AND_EFFECT je DENY; nur der vollständige Grant wirkt. Revocation zwischen Check und Effect wird an der Effektzeit abgefangen.
- **11 Wissenschaft ≠ Freigabe:** PENDING und SCIENTIFIC_REJECT erzeugen niemals einen Adoptionseffekt; nur APPROVE_SCIENCE plus separates AUTHZ führt zum Registry-Effekt.
- **12 Datenschutz/Token-Neutralität:** Public-Projektion als getypte Allowlist (Zahlen, kurze unkritische Strings); Sensitive (`SENSOR-RAW-CONFIDENTIAL`, `sk-SECRET-…`) treten nicht auf; der wesentliche Pfad (Validierung, Recovery, Autoritätsprüfung) läuft vollständig offline ohne externen Token-Dienst.

## Grenzen

Der Journal-Store ist eine In-Process-Konstruktion: „Atomic apply" ist hier Single-Thread-Atomizität plus Crash-Injektion, keine echte WAL. IPC-/Prozessgrenzen (separate Prozesse) sind nicht ausgeführt (NOT_RUN). Für R47-09/CUR-03 ist die Reproduktion gegen echte SQLite/HTTP-Pflichtbestandteil.
