# 09 · R8-G — Konkretes OPPO-/NEXUS_APP-/BodyTwin-Integrationsfundament (R46-9-Vorbereitung)

Status: PASS_CANDIDATE (C1, Design) · Keine Geräteoperation, keine Installation, keine Veröffentlichung.

## 1. Quelle-zu-Modul-Matrix (alle R8-Ergebnisse zugeordnet)

| Forschungsergebnis | OPPO/L0-Quelle | NEXUS_APP (Android) | Transfer/Speicher | BodyTwin-Projektion (L3) |
|---|---|---|---|---|
| Exaktes Q_d-Orakel mit Vorzeichenbindung an A (R8-A) | Sensorfehlermodell-Diskretisierung (θ̇=−b) | Filtermodul nutzt gebundene Fixture (`R8A_golden_fixture.json`), KEINE improvisierten Q-Werte | Kovarianzfeld im Record `cov-v2` mit skalierter PSD/SPD-Klassifikation | Unsicherheitsanzeige nur mit Modellidentität |
| Strikter Eingangspunkt wire_validate_v2 (R8-B) | Ereignisbytes exakt serialisieren | **Intake-Gateway**: Schema-Diskriminator, kanonische Dezimalticks, Registry-Klassen | Validierung vor Duplikatbehandlung (erzwungen) | project_L3 rekursiv; private/rohe/digest-Felder strippen |
| Transferkern mit Idempotenzschlüssel/Epoche/STOP (R8-C) | Outbox-Adapter (persistiert vor Lieferung) | WorkManager-Worker mit **applikationsseitigem** Retry-Deckel (2 transient; WorkManager limitiert nicht nativ — Beleg in R8-D) | HTTP mit Content-Digest (RFC 9530); Resultcodes COMMITTED_LOCAL/DUPLICATE/CONFLICT/HOLD/DENIED/UNKNOWN | Generierungszeiger = Veröffentlichungszeit; Readback = VERIFIED_MOCK |
| Freshness aus Quellalter, 304-inert (R8-C/D) | capture_ns unveränderlich | Cache nicht als Messung führen | 304 verändert nichts (N25-PASS) | FRESH/STALE/UNKNOWN/NO_DATA typisiert |
| HAC-Grenzen (R8-E) | — | Diagnostikbandbreite **vorab registrieren**; keine nachträgliche Optimierung | NIS nur mit Innovationsnachweis | Unsicherheitsetiketten mit Grenzen ausweisen |
| 69-Fälle-Korpus + 16-Vektor-Parität (R8-F) | — | JVM-Kandidat: Paritätsvektoren in Android-Runtime als nächster Schritt (Kotlin NOT_RUN bis dahin) |WWW-Kandidat: dieselben Vektoren in Browser-Runtime | Abnahme über identische Urteilsbytes |
| HAC-DANIS-Literatur (R8-H) | — | Rolling-Window-Diagnostik als Designkandidat (Autoren-Future-Work) | — | Unsicherheitstests mit Size/Power-Studie verknüpfen |

## 2. Technische Abnahmekriterien (R46-9-konform, prüfbar)

1. Jede übertragene Kovarianz trägt Modell-ID, Zustandsordnung, Einheiten, Layout, Diskretisierung; Abnahme = Fixture-SHA-Match.
2. Intake-Abnahme: 18/18 Probe-Suite-Urteile + 16/16 Vektorparität auf der Zielruntime (nicht auf der Entwicklerruntime).
3. Transfer-Abnahme: 18/18 Kernprüfungen inkl. beider Abbruchtests; Resultcodes kontraktidentisch; `integrity_check` ok.
4. Zeitabnahme: Quellzeit-Immutabilität über 304/Retry/Zweitabruf (N25/P05-PASS-Zustand reproduzierbar).
5. Statistikabnahme: jede Unsicherheitsanzeige führt ihre Bandbreitenregel, ihr Modell und ihre Size-Grenze (C1-Qualität) mit.
6. Abbruchkriterien (Falsifikatoren): asynmetrisches Q_d aus Produktion, DENIED-freie Akzeptanz fremder Schemata, FRESH nach Quellzeitüberschreitung, NIS ohne Innovation, nichtfinites öffentliches Feld — jeder Eintritt ist ein Integrationsstopp.

## 3. Erforderliche physische Referenzen (unverändert offen)

Historische 14 physische Gates bleiben 0/14 (ALT_D aktiv) — keine neue Erfassung in dieser Runde (Auftragsverbot). Für R46-9: endliche stationäre Diagnostik bleibt **Vorschlag** ohne Autorität; D1–D3 pending; E23 HOLD; W1/B01–B05 OPEN.

## 4. Reversible Integrationsschritte (Reihenfolge)

(1) Fixture-Bindung in den Filtermodulen (pure, rücknehmbar); (2) Intake-Validator als Gateway vor jedem Store (feature-flag); (3) Outbox + Transferkern im Testnetz (kein Produktivhost); (4) Projektions-/Readback-Schicht hinter soft-view (BodyTwin-Viewer ist Phase 5 NOT_AUTHORIZED — meine Live-Beobachtung, R8-H); (5) Diagnostik (NIS/HAC) zuletzt, nur mit registriertem Design. Jeder Schritt ist einzeln revertierbar und ohne Produktivschreibzugriff.

## 5. R46-9-Vorbereitung

Diese Matrix, die 36 ausgeführten Design-Kontrollen und die Kuratierungsregeln (N29) bilden die konsolidierte Grundlage für den einzigen nachfolgenden Cursor-Übergang nach operator-deklarierter R46-9-Schließung. Keine vorzeitige Übergabe (CURSOR_ACTION = NONE).
