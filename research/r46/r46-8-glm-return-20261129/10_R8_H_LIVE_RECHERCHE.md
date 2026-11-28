# 10 · R8-H — Eigenständige Live-Forschung und wissenschaftliche Quellenprüfung

Status: PASS_CANDIDATE (C1) · Ausgeführt: ja · Beobachtungszeit UTC: 2026-11-29 (Tagesfenster) · Abrufe aus meiner Sandbox, jeweils direkte Primärquellenaufrufe.

## 1. Verifizierte Primärquellen (mit Identität, Version, Beobachtung)

| Quelle | Identität/Version | Beobachtung (mein Abruf) | Relevanz |
|---|---|---|---|
| rfc-editor.org — RFC 9530 | Standards Track, Feb 2024, obsoletes RFC 3230; Felder Content-Digest/Repr-Digest/Want-* | direkt abgerufen, Inhalt bestätigt | Trennung Inhalts-/Repräsentationsintegrität; im R8-C-Transport als Content-Digest umgesetzt |
| developer.android.com — Android 17 QPR3 Release Notes | Beta 4: **2026-11-12, Build DP11.261030.003**; Beta 2: 2026-10-20, DP11.261002.005 | direkt abgerufen; Issue **#568078965** (Bewegungssensoren nach Face Unlock/Kamera aktiv → hoher Leerlaufverbrauch) unter Beta 2 gelistet | Bestätigt AXIOMs R7-Quellenbefund aus eigener Primärsicht; **API-33-Applicability weiterhin NOT_ESTABLISHED** |
| 9to5google (2026-10-20) / r/android_beta | Sekundärquellen | abgerufen über Websuche-Snippets | Unabhängige Korroboration von #568078965 |
| developer.android.com — WorkManager | Backoff LINEAR/EXPONENTIAL, Result.retry() | direkt abgerufen | Keine native Retry-Obergrenze (auch codelab-Issue #63) → applikationsseitiger Deckel nötig (R8-C umgesetzt) |
| sqlite.org — atomiccommit.html / wal.html | Dokumentationsstand 2026 | direkt abgerufen | Grenze meiner SIGKILL-Abbruchtests dokumentiert; Versionen 3.54.0/3.54.1 (Okt 2026), 3.50.8/3.44.7 (2026-11-13) vs. Sandbox 3.53.1 |
| arxiv.org — **2611.03477v1** (HAC-DANIS) | „A heteroskedasticity and autocorrelation consistent test for process noise calibration of Kalman filters in multi-sensor orbit determination" | abgerufen (HTML v1) | **Materieller Forschungskandidat C1** (s. u.); AXIOMs früherer arXiv-Abruf war fehlgeschlagen — dieser Befund ist neu aus meiner Sicht |
| nexus-mobile.de/bodytwin/ | **NEXUS_OMEGA_BODYTWIN_VIEWER_20260914_R0, Stand 15.11.2026, Phase 5, NOT_AUTHORIZED, Soft-View/Hard-Evidence-Rollentrennung** | read-only GET erfolgreich | AXIOMs direkter Abruf war zuvor fehlgeschlagen; meine Beobachtung: Seite live, keine klinische Validierung ausgewiesen |
| datatracker.ietf.org — resumable-upload-16 | zuletzt aktualisiert **2026-11-22** (≤7 Tage) | abgerufen über Suche | Wiederholungs-/Resumee-Semantik für künftigen OPPO→Server-Transfer als Beobachtungsposten |
| datatracker.ietf.org — no-vary-search | HTTP-Caching-Erweiterung | abgerufen über Suche | Cache/Query-Semantik für BodyTwin-Abfrageschicht, Design-Posten |
| arxiv 2509.23256 (Prewhitening-HAC), arxiv 2603.03997 (räumliche HAC-Bandbreite), Müller 2014 (Princeton) | Bandbreiten-Defekte/Studien | über Suche identifiziert | Stützen die R8-E-Befunde unabhängig |

## 2. Materieller Forschungskandidat (Auftragsforderung: mindestens einer)

**R8-H-C1 — HAC-DANIS × eigene Size-Studie.** Die gefundene HAC-DANIS-Arbeit (arXiv 2611.03477v1) schlägt einen HAC-Test für Prozessrausch-Kalibrierung von Kalman-Filtern vor und benennt als Future-Work selbst: „a data-driven bandwidth in place of the fixed rule" und „an empirical study of the size and the power of the test with repeated runs". Meine R8-E-Monte-Carlo liefert genau diese fehlende Size-Evidenz für die NW-Regelbandbreite (37.3 % statt 5 % bei ρ=0.9, N=200). **Kandidat:** eine vorab registrierte Size/Power-Studie für den HAC-DANIS-Kumulatstatistik-Fall mit Rolling-Window-Variante (Autorenvorschlag) als R46-9-Designposten; falsifizierbar durch reproduzierbare Monte-Carlo-Seeds. Kein Anspruch auf Kalibrierung realer OPPO-Kovarianzen.

## 3. Negativbefunde und Kuratierung (N29)

- Quellenfamiliendung: Android-Beta-Infos erschienen in ≥4 Mirrors (Herstellerseite, Reddit, 9to5google, bayton.org) — als **eine** Quelle mit korroborierenden Zeugen gezählt, nicht als vier Stimmen. Die R7-Returns teilen nach Adjudikation einen Lineage-Kontext; ich vergabe ausdrücklich keine Rangfolge aus Quellen- oder Archivanzahl.
- Der erfolgreiche BodyTwin-GET ersetzt **nicht** ein Validierungsergebnis: die Seite deklariert selbst Phase 5 NOT_AUTHORIZED und keine klinische Validierung; mein Befund ist ein Read-Only-Zustandsnachweis (Version, Stand), keine Freigabe.
- Kein Abruf von privaten Routen; keine Schreiboperation; Abrufe ohne Erfolg blieben UNKNOWN (keine Ausfallpostulate).
- 7-Tage-Fenster: resumable-upload-16 (2026-11-22) ist der einzige gefundene Objektaktualisierer im strikten 7-Tage-Fenster; SQLite-Patch-Veröffentlichungen 2026-11-13 liegen 16 Tage zurück (30-Tage-Fenster), dokumentiert.

## 4. Ressourceneffizienz

9 Suchen/abrufende Objekte, 2 Abrufversuche pro Route überschritten nie; 2 ursprünglich fehlgeschlagene Objekte (QPR3-Detail, BodyTwin) wurden durch alternativen Direktaufruf aufgelöst — Detail in Resource-Balance.
