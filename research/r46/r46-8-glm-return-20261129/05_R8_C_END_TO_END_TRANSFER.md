# 05 · R8-C — Durchgängiger Evidenztransfer, Persistenz und Readback

Status: PASS_CANDIDATE (C1) · Ausgeführt: ja · Skript: `scripts/r8c_transfer_e2e.py` · Ergebnisse: `results/R8C_results.json` · **18/18 Prüfungen PASS**

## 1. Architektur (unabhängige Expertenreferenz, nicht Kopie der AXIOM-Referenz)

Zwei getrennte SQLite-Dateien (WAL, synchronous=FULL), Verbindungen pro Aufruf (Thread-affin), drei über HTTP getrennte Rollen:

- **Sender/Outbox** (`outbox.db`): persistenter L0-Payload vor jeder Lieferung, Attribut `attempts` (Budget), `ack` (Transportbestätigung, **getrennt vom Commit**).
- **Intake** (`intake.db`): Validierung über den vollständigen R8-B-Eingangspunkt **vor** Duplikatbehandlung; Idempotenzschlüssel = SHA-256(principal|action|scope|epoch|payload_sha) — bindet Prinzipal, Aktion, Scope, Epoche/Lease und Payload; Quarantänentabelle für Konflikte; Snapshot + geschützter Generierungszeiger (Compare-and-Swap) im **selben** lokalen Transaktionsblock; STOP-Flag, Epoche und Lease werden **am Commit** geprüft (N23).
- **Transport**: echter lokaler HTTP-Loopback (`127.0.0.1`, zufälliger Port, `http.server`); `Content-Digest: sha-256=…` nach RFC 9530-Semantik (Nachrichteninhaltsintegrität, getrennt von Repräsentationsintegrität); endliche Wiederholungen (Deckel: 2 transiente Wiederholungen pro Route, Auftragsvorgabe); ein GET-Endpunkt mit ETag/If-None-Match → **304**.
- **Observer**: separater **Prozess** (subprocess), eigene Verbindung, rekompilierter Digest, Quellzeit-basierte Freshness → `VERIFIED_MOCK` bzw. `HOLD_MISMATCH`.

Resultcodes nach Transfervertrag: COMMITTED_LOCAL, DUPLICATE, CONFLICT, HOLD_ORDER (Gen/Epoche/Lease), DENIED (STOP/Validierung/Budget), VERIFIED_MOCK, UNKNOWN.

## 2. Prüfergebnis: 18/18

| Prüfung | Auftrag-ID | Ergebnis |
|---|---|---|
| Late/reordered Generierung | R8-N17 | HOLD_ORDER, Zeiger unberührt |
| Fehler vor Zeigeraktualisierung (injiziert) | R8-N19 | ROLLED_BACK; accepted=0, Zeiger=0 |
| Lokaler Commit über echten HTTP-Transport | R8-P03 | COMMITTED_LOCAL |
| ACK vom Commit getrennt | N18 | Outbox-ack erst nach Empfangsbestätigung |
| Unabhängiges Readback (separater Prozess) | R8-P03 | VERIFIED_MOCK, Digest-OK, gen=1 |
| Wiederholung nach verlorener Bestätigung | R8-P04 | DUPLICATE, kein neuer Effekt, Versuche ≤ Deckel |
| Gleicher Schlüssel, anderer Body | R8-N16 | **CONFLICT + Quarantäneeintrag** |
| Veraltete Generierung setzt Zeiger nicht zurück | R8-N21 | HOLD_ORDER, Zeiger bleibt 2 |
| STOP am Commit | R8-N23 | DENIED_STOP_FLAG |
| Epoche-Mismatch am Commit | R8-N23 | HOLD_EPOCH_MISMATCH |
| **Echter SIGKILL nach Commit, vor ACK** | R8-N20b | Kind-Commit dauerhaft (WAL/atomic commit), Sender-Seite UNKNOWN → durch Readback aufgelöst |
| **Echter SIGKILL vor Commit** | R8-N20a | Transaktion gerollt zurück, Zeile absent, `integrity_check` ok |
| Budget/Contention, 2 gleichzeitige Lieferungen | R8-N24 | BEGIN IMMEDIATE serialisiert, Versuche ≤ 3, keine Doppel-Belegung derselben Generierung |
| 304 verändert Quellzeit nicht | R8-N25 | 304 geliefert; source_time_ns unverändert |
| Abruf-Fehlschlag typisiert | R8-N26 | UNKNOWN nach begrenzten Versuchen (kein Outage-Postulat) |
| FRESH→STALE bei identischem Digest | R8-P05 | Digest identisch, Urteil nur aus Quellalter (10→100 Zeiteinheiten) |
| Manipulierter Snapshot | R8-N22 | HOLD_MISMATCH durch Observer erkannt |
| Integrität beider Datenbanken | — | `PRAGMA integrity_check` ok (beide) |

## 3. Materielle Erweiterungen gegenüber der AXIOM-Referenz

Die Referenz (05_REFERENCE.py, von mir reproduziert: 14/14, Ausgabe-Identität mit 06_RESULTS.json) erklärte ausdrücklich: „no real HTTP, process crash, power loss". Meine Referenz führt erstmals in dieser Runde **echte lokale HTTP-Transporte** (mit RFC-9530-Digest-Prüfung und 304-Semantik) und **echte OS-Prozessabbrüche** (SIGKILL vor und nach Commit) aus. Befund: der Commit bleibt nach SIGKILL **dauerhaft** (SQLite Atomic-Commit via WAL), die Senderseite sieht UNKNOWN und muss durch unabhängiges Readback aufgelöst werden — genau die im Vertrag geforderte UNKNOWN-Reconciliation, keine Annahme „gesendet = gespeichert".

## 4. Explizite Nicht-Ansprüche

Keine verteilte Exactly-once-Aussage: lokale Atomarität + idempotente Wiederholung + begrenzte Retries ergeben zusammen keinen garantierten verteilten Exactly-once-Effect; der transportlose UNKNOWN-Fall bleibt ein typisierter Zustand. Keine Authentifizierung, kein Stromausfall-Test, keine Produktiv-Authentifizierung, keine Geräteoperation. Der separate Observer ist ein unabhängiger Prozess, aber keine authentifizierte dritte Instanz.
