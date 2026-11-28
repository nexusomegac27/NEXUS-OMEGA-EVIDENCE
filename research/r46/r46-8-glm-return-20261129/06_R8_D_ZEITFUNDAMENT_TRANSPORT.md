# 06 · R8-D — Zeitfundament und Transportsemantik

Status: PASS_CANDIDATE (C1) · Primärquellen selbst abgerufen (UTC-Beobachtung 2026-11-29); Design-Tests N25/N26 ausgeführt in R8-C.

## 1. Ausgeführte Zeitunterscheidung

Vier Zeitarten werden im Transferkern strikt getrennt: **Quellzeit** (capture_ns, unveränderlich im Snapshot), **Empfangszeit** (committed_at), **Veröffentlichungszeit** (Generierungszeiger), **Abrufzeit** (nur Beobachtungsargument). Nachweis P05: derselbe Snapshot bei Alter 10 → FRESH, bei Alter 100 → STALE, Digest in beiden Fällen identisch — ein erneuter Abruf verwandelt eine historische Beobachtung **nicht** in eine aktuelle. N25: ein HTTP-304 (Cache-Gültigkeit) verändert weder Quellzeit noch Generierung — Transportfrische ≠ Messfrische. N26: Abruf-Fehlschlag ist ein typisiertes UNKNOWN, kein Nachweis eines Quell-Ausfalls.

## 2. RFC 9530 — Digest Fields (direkt abgerufen, rfc-editor.org)

Feldnamen verifiziert: `Content-Digest` (Nachrichteninhaltsintegrität), `Repr-Digest` (Repräsentationsintegrität), `Want-Content-Digest`, `Want-Repr-Digest`; Standards Track, Februar 2024, obsoletes RFC 3230 (Digest/Want-Digest). Integration: mein Transport prüft `Content-Digest` gegen die tatsächlichen Nachrichtenbytes (Abweichung → CONFLICT-Kanal); Repr-Digest wäre für die Repräsentationsebene des späteren produktiven Endpunkts zu führen — beide Ebenen dürfen nicht vermischt werden.

## 3. RFC 9111 — HTTP Caching / 304 (Design + Ausführung)

304-Antworten sind nur eine Cache-Validierung: keine neue Messung, keine Quellzeitänderung. In R8-C ausgeführt (N25-PASS). Recherche-Befund der letzten Tage: der Entwurf `draft-ietf-httpbis-no-vary-search` erweitert die Cache-Semantik (URI-Query-Auswirkung auf Caching) — für die spätere BodyTwin-Abfrageschicht als Beobachtungsposten vermerkt, keine Implementierung.

## 4. Android — Sensor-Lifecycle und WorkManager (developer.android.com, direkt verifiziert)

- WorkManager: Retry-Semantik über `Result.retry()` und Backoff-Richtlinien **LINEAR/EXPONENTIAL**; es gibt **keine native Obergrenze der Wiederholungen** (dokumentiert auch in android/codelab-android-workmanager Issue #63). Integrationsfolge (R8-G): das Wiederholungsbudget muss applikationsseitig gesetzt werden — mein Transferkern setzt genau so einen Deckel (2 transiente Wiederholungen).
- Geplante Arbeit ist keine Sensorzeit und kein Exactly-once: WorkManager-Schedules liefern Ausführungszeitpunkte, keine Ereigniszeiten; Sensor-Listener enden mit genehmigtem STOP (Designregel aus dem Vertrag, als Design-Kriterium übernommen, keine Produktivänderung).
- **Quellenrevision verifiziert (direkt am Herstellerprimärquell):** Android 17 QPR3 — Beta 1 (02.10.2026, DP11.260918.005/006), Beta 2 (20.10.2026, DP11.261002.005), Beta 3 (29.10.2026, DP11.261016.003/004), **Beta 4 (12.11.2026, Build DP11.261030.003)**. Der Bewegungssensorfehler (hoher Leerlauf-Batterieverbrauch durch nach Face Unlock/Kamera aktive Bewegungssensoren, **Issue #568078965**) ist in den Release Notes unter **Beta 2** gelistet und durch zwei unabhängige Sekundärquellen (9to5google 2026-10-20; r/android_beta) bestätigt. **Anwendbarkeit auf OPPO mit Android 13 / API 33: NICHT ETABLERT** — der Befund betrifft Android 17 QPR3; als Regression-Design (nicht als Geräteaussage) aufgenommen.

## 5. SQLite — Atomarität und WAL (sqlite.org, direkt verifiziert)

`atomiccommit.html` und `wal.html` bestätigen: Atomarität gilt pro Datenbankdatei/Transaktion; WAL erreicht Atomarität über einen anderen Mechanismus als der Rollback-Journal. Meine R8-C-Abbruchtests (echtes SIGKILL) haben genau diese Grenze empirisch getragen: Commit dauerhaft, uncommitted transaktion gerollt. Versionslage: meine Sandbox SQLite **3.53.1**; veröffentlicht 3.54.0 (2026-10-09), 3.54.1 (2026-10-16), Patch-Veröffentlichungen 3.50.8/3.44.7 (2026-11-13). Versionsunsicherheit dokumentiert; keine Verhaltensänderungsnutzung ohne Prüfung.

## 6. Restgrenzen

Keine echte Netzwerklatenz/-verlustmessung außerhalb des Loopbacks; keine authentifizierte Uhrquelle (NTP/Trusted Time) ausgeführt; die GET-304-Sequenz ist ein Mock-Endpunkt, kein Produktiv-Cache. BodyTwin-Abruf siehe R8-H (erfolgreich, read-only).
