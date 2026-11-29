# R46-8 Quellenregister — GLM-Lane R1 (Vibe/GLM)

Abrufzeitraum: 2026-11-29T03:40Z–03:50Z (Batch-Fenster; Sandbox-Zeitgabe 2026-11-29T03:42:44Z). Priorität letzte 7 Tage; Fundamente älter. Alle Passagen wörtlich aus den abgerufenen Bytes; keine Spiegel-Deduplizierung über Familiegrenzen hinweg; Quarantäne vor Verwendung beachtet (Appplizierbarkeit separat markiert).

## Materiale Neufunde dieser Runde (vorherige Abrufe schlugen fehl)

1. **BodyTwin-Live-Seite** — https://www.nexus-mobile.de/bodytwin/ — direkter Lesezugriff ERFOLGREICH (zuvor in R46-7/R8-Auftrag: „cache miss / inaccessible“). Abruf UTC 2026-11-29T03:43Z. Wörtliche Passagen: „canonV8.4.5“, „last_verified2026-09-12T07:57:00+02:00“, „**HASH-MATCH ≠ WISSENSCHAFTLICHE WAHRHEIT**“, „Bodytwin wissenschaftlich validiert**NO · RESEARCH_FOUNDATION_C1**“, „Consent-Bindung**OPEN**“, „Trial 001**DESIGNED_NOT_EXECUTED**“, „Letzte Hostinger-Feed-Erzeugung**2026-11-22T21:55:02Z (Hostzeit, unbeglaubigt)**“, „Letzte echte Datenquellenänderung**2026-11-07T20:50:02Z · QUELLBYTES UNVERÄNDERT**“, „Reducer-Sequenz**4332**“, „Governance**SOURCE_GAP · HOLD_DEPLOY_GAP · HOLD_R9_MJS_PREREQUISITE**“, „Abruf ≠ neue Messung ≠ wissenschaftliche Validierung.“, „Keine physische Sensoraufnahme. C1-Recherche, kein klinischer Befund.“ Applizierbarkeit: direkte Selbstauskunft der öffentliche Zielseite; keine Unabhängigkeit der Zeitangaben (Geräte-/Hostuhr).

2. **arXiv 2611.03477** — „A heteroskedasticity and autocorrelation consistent test for process noise calibration of Kalman filters in multi-sensor orbit determination“, Antonio Malaver, Jose M. Montilla, Rafael Vazquez, eingereicht 2026-11-02 (Seite 2026-11-03). https://arxiv.org/abs/2611.03477 — direkter Abruf ERFOLGREICH (zuvor fehlgeschlagen). Wörtlich (Auszug Abstract): „This work presents the Heteroskedasticity and Autocorrelation Consistent Dimensionless Averaged Normalised Innovation Squared (HAC-DANIS) test, which evaluates process noise calibration from the innovation sequence of the filter, without ground truth. The normalised innovation squared (NIS) of each measurement is divided by its dimensi[on]…“ Appplizierbarkeit: Domäne E (HAC/NIS); als Kandidat registriert, NICHT in W-E1/E2 integriert.

## Fortgeführte Primärquellen (erneut abgerufen oder bestätigt)

3. **RFC 9111 (HTTP Caching)** — https://httpwg.org/specs/rfc9111.html — Abruf 2026-11-29T03:41Z. Wörtlich (§4.3.4): „If the response to the forwarded request is 304 (Not Modified) and has an ETag field value with an entity tag that is not in the client's list, the cache MUST generate a 200 (OK) response for the client by reusing its corresponding stored response, as updated by the 304 response metadata“. Stützt W-D1: 304 aktualisiert Metadaten, erschafft keine neue Beobachtung.

4. **RFC 9530 (Digest Fields)** — https://www.rfc-editor.org/info/rfc9530 — Abruf 2026-11-29T03:44Z, DOI 10.17487/RFC9530 (Februar 2024). Content-Digest vs. Repr-Digest; Integrität ≠ Autorisierung.

5. **RFC 9110 (HTTP Semantics)** — https://www.rfc-editor.org/rfc/rfc9110.html — fortgeführt aus R8-Auftrag (03_SOURCES.md), Bedingungs-GET/Validatoren.

6. **SQLite: Atomic Commit** — https://www.sqlite.org/atomiccommit.html — direkter Abruf 2026-11-29T03:43Z (32.793 Bytes). Wörtlich: „the atomic commit logic within SQLite makes it appear as if the changes for a transaction are all written instantaneously and simultaneously.“

7. **SQLite: Write-Ahead Logging** — https://www.sqlite.org/wal.html — Abruf 2026-11-29T03:41Z. Wörtlich: „a COMMIT can happen without ever writing to the original database, which allows readers to continue operating from the original unaltered database while changes are simultaneously being committed into the WAL.“

8. **Android WorkManager: Arbeitsanfragen definieren** — https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work?hl=de — direkter Abruf 2026-11-29T03:43Z (Seite 2026-11-11). Wörtlich: „WorkManager unterstützt zwei Backoff-Richtlinien: LINEAR und EXPONENTIAL. Sie sind jedoch nie kürzer als die in Ihrer Konf[iguration]…“ (Retry-Backoff ≠ Sensorzeit ≠ exactly-once).

9. **Android 17 QPR3 GSI-Binaries und Release-Notes** — https://developer.android.com/about/versions/17/qpr3/gsi-release-notes — Abruf 2026-11-29T03:45Z. Wörtlich (Build-IDs): „gsi_gms_arm64-exp-DP11.261030.003-16847878-8022f123.zip“ usw. → primäre Bestätigung der Beta4-Revision DP11.261030.003 (2026-11-12).

10. **Android Developers' Blog: Vierte Betaversion von Android 17** — https://developer.android.com/blog/posts/the-fourth-beta-of-android-17?hl=de — Abruf 2026-11-29T03:45Z. Wörtlich: „Android 17 hat Beta 4 erreicht, die letzte geplante Betaversion dieses Releasezyklus.“

## Sekundär/Kontext (nur mit Quellenwert gekennzeichnet)

11. phpmagazine.net (2026-11): RFC-9530-Erklärung (sekundär, Credibility 3/5) — Bestätigt Content-vs-Representation-Unterscheidung.
12. quantmemo.com: Newey-West HAC / Prewhitening-Bandwidth (sekundär, 3/5) — Didaktik, kein Primäranspruch.
13. Frontiers Public Health 2026 (10.3389/fpubh.2026.2025473, sekundär für HAC-Bandbreitenpraxis 4·(T/100)^(2/9)).
14. github.com pypose Issue #433: Entkopplung von Kovarianzstabilisierung von Batching — stützt typed-abstention statt Clipping (W-A6/W-A7-Konsistenz).
15. borncity.com / androidauthority.com (QPR3-Beta-Berichterstattung, sekundär, 3/5) — nur Orientierung; Primärquellen sind Nr. 9/10.

## Ausdrücklich NICHT behauptet

- Keine neuen physischen Messungen; kein APK-Install; kein WWW-Schreibzugriff.
- Fehlgeschlagene Abrufe dieser Runde: keine (beide R8-Restposten erfolgreich aufgelöst). Sollten künftige Abrufe fehlschlagen: getippt UNKNOWN, keine Outage-Behauptung (W-D2).
- Alle Quellen unter Quarantäne bis Unabhängigkeits-/Appplizierbarkeitsprüfung; keine Rang- oder Quorum-Ableitung aus Quellenlinie.
