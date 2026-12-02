# R48-6 NEXUS-IAP V0.3 Effect Contract (Lane GLM R1)

Modus: LOCAL_DRY_RUN_MOCK_SYNTHETIC_CREDENTIALS_ONLY. Keine echten Credentials, kein Live-Push, keine Webhook-Aktivierung, keine bezahlten Aufrufe, keine Modellaufrufe.

## Reparierte Defektklassen (gegenueber V0.2 / Producer-Broker)

1. X08 stale replay (P-01): Erstantrag ok; Replay desselben Effekts nach TTL-Verfall oder mit Readback-Mismatch -> STALE_REPLAY_DENIED (ok=false, fresh=false). Referenzdefekt war ok=true bei readback_digest_match=false.
2. X09 unknown Policy (P-02): unbekannte Policy ohne trusted-registry Binding -> DENY_UNKNOWN_POLICY; falscher Expected Head -> DENY_HEAD_MISMATCH. EFFECT_APPLIED nur mit registrierter Policy UND passendem Head.
3. X10 empty artifact (P-03): leeres Artefakt -> DENY_EMPTY_ARTIFACT; Digest, der nicht zum Artefakt passt -> DENY_DIGEST_MISMATCH.

## Vertragsregeln (P-04 bis P-10)

- P-04 Binding: principal, action, repo, ref, orderId, revision, digest sind Pflicht; jeder fehlende Slot -> BINDING_INCOMPLETE (7/7 abgelehnt im Test). NO_PARTIAL_BINDING.
- P-05 Atomaritaet: CAS auf orderId; zweiter Writer -> DENY_DUPLICATE; Wiederholung nach Erfolg erzeugt keinen zweiten Chain-Eintrag (kein lost-ACK-Doppelapply); Revocation ist pro Order, andere Orders unberuehrt.
- P-06 Kanonische Serisierung (RFC 8785-lite): sortierte Keys, int64-Zeitstempel als ns-String (kein Praezisionsverlust), NONFINITE_REJECTED bei Infinity/NaN; Duplikat-Keys kollabieren deterministisch.
- P-07 Hash-Chain: je Eintrag h = sha256(prev | orderId | digest); Fork (veraenderter Digest) und Truncation werden gegen den unabhaengigen Checkpoint erkannt; Replay abgewiesen.
- P-08 Archive: Groessen-Bound (1000 Zeichen) erzwungen; SECRET-Inhalte werden redigiert; Readback ist exakt und digest-konsistent; public-safe.
- P-09 Untrusted Workflows: der Broker feuert selbst keinen Webhook (0 Calls), keine Auto-Aktivierung, lokaler Fallback; NO_AUTOMATIC_ADOPTION.
- P-10 Drei getrennte Bahnen: Memory (Effects-Map), Publication (nur bei ok=true), Scientific Acceptance (unabhaengig vom Transport). Bei DENY bleibt die Effects-Map byte-identisch (denied-state Invarianz).

## Inventar-Diff V0.2 -> V0.3

- NEU: TTL-Verfallspruefung im Replay-Pfad (fresh-Flag), Expected-Head-Abgleich, Empty-Artefakt-Check, Checkpoint-Laenge, Redaktion + public-safe, denied-state Invarianz, kanonisches JSON mit int64-ns-String.
- UNVERAENDERT: Mock-Credential-Modus, keine echten Pushes, Offline-Betrieb.

## Grenzen

- V0.3 ist ein Kandidat in einem Dry-Run. Es gibt keine Produktionsfreigabe, keinen unabhaengigen Penetrationstest und keine echten Signaturen (Signatur-Pruefung ist als Struktur vorhanden, nicht kryptografisch belastet).
- Der Vertrag ist so ausgelegt, dass eine Freigabe nur nach unabhaengiger Adjudikation durch AXIOM erfolgen kann.
