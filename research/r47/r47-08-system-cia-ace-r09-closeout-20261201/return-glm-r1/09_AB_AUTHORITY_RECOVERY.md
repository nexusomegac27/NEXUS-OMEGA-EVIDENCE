# 09_AB_AUTHORITY_RECOVERY — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

Agent-Border-Autorisierungs-, Recovery- und Neutralitätsklassen aus SYS08-10/11/12 (alle PASS) plus Live-Census der Zieloberfläche. Historische Regressionen (R05/R06 sieben AB-X-/SS-Klassen; R07 all-NOT_RUN-/C2-Gate) werden als in-process Reproduktionen geführt und bleiben als Pflichtregressionen für R47-09/CUR-03 erhalten.

## Autorisierung an der Effektzeit (SYS08-10)

Sechs Fälle: vollständiger Grant → GRANT; WRONG_SUBJECT, WRONG_ACTION, EPOCH_MISMATCH, EXPIRED (tick 150 > 100), REVOKED_BETWEEN_CHECK_AND_EFFECT → je DENY mit getypter Ursache. Kernregel: Der Check zum Zeitpunkt t1 ersetzt nicht die Prüfung zur Effektzeit t2; Widerruf dazwischen wird wirksam.

## Wissenschaft ↔ Integrationstrennung (SYS08-11)

PENDING und REJECT erzeugen niemals einen Adoptionseffekt (NONE); nur APPROVE_SCIENCE plus separate Integration-Autorisierung führt zum atomaren Registry-Effekt. Ein Anrufergelieferter Zähler gilt nicht als Autorität; Quarantäne-Intake bleibt zulässig, wenn wissenschaftliche Evidenz unvollständig ist.

## Recovery-Klassen (SYS08-07/08/09, SYM08-04)

Crash vor Commit (kein Effekt), Crash nach Journal (durable, UNKNOWN, Readback entscheidet, kein Auto-Retry), deterministisches Restart-Replay, dreifacher byte-exakter Rollback mit CAS-Schutz. SYM08-04: Recovery + Rollback vollständig im Sandbox-Store; **keine Produktionsadoption**.

## Live-Census (Order F, read-only)

- Zieloberfläche `https://www.nexus-mobile.de/ai/agent-border/` ist erreichbar (18.180 Zeichen gelesen). Bestätigt im Live-Text: „NEXUS IS NOT A TRUTH ORACLE", „EVERY ACTION REQUIRES SEPARATE AUTHORITY", `CLAIM_CEILING = C1_DESCRIPTIVE_ONLY`, `CLAIM_AUTHORITY = NONE`, `PROMOTION = NO`, `REAL_EXTERNAL_TEST = NOT_NOW (Operator-reserved)`, WORM-Prinzip („Drift wird erhalten, nicht geheilt"), API-Pfad `/ai/agent-border/api/v1/{health,intake,candidate-status,wisdom,reference-panel}`, CANARY-Klasse als SYNTHETIC (REFUSE-Verhalten dokumentiert). Census-Befund: **ACCESSIBLE** (kein SOURCE_GAP).
- Kein Schreibzugriff, keine Registry-Änderung, keine Hostinger-/WWW-Aktion (WWW_LIVE_WRITE = NO).

## Token-Neutralität (External Token Neutrality Law)

Der wesentliche Pfad (Parservalidierung, Manifestprüfung, Recovery/Replay, Autoritätsprüfung) läuft vollständig offline ohne externen tokenbasierten KI-Dienst (SYS08-12). Externe Inhalte werden nicht privilegiert ausgeführt; kein untrusted-PR-Exec.

## R47-09-Delta

Vollständige Übergabe in 17_R09_AGENT_BORDER_DELTA.md; Issue #48 bleibt unverändert erhalten; keine bestehende Registry-/Live-Änderung ist jetzt autorisiert.
