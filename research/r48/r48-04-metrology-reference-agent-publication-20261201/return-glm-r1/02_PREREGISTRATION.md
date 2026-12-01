# 02 PREREGISTRATION (R48-04, GLM R1)

Praeregistriert vor Auswertung, abgeleitet aus 00_ORDER.md (Abschnitte A-H + PUB) und 04_TEST_MATRIX.json (42 Designs R48-04-T-0001..0042/r00, Aliase M01-M16, V01-V08, SO01-SO06, PUB01-PUB12).

## A. Metrologie / Zeit und Frame-Referenz (M01-M07, M13)

- M01: Int64-Nanosekunden exakt; float32-Kollaps absolut vs relative Subtraktion; Witness X0004 (P02c: 12019 Samples, 1789 float32-eindeutige absolute Zeitstempel, relative ALL retained).
- M02: Drei Zeitdomaenen (event/receive/render) getrennt; Out-of-Order-Ankunft wird nicht in Ereignisordnung umgeschrieben.
- M03: Halboffenes Fenster [lo, hi); fehlendes t0 typisiert verweigert; kein retrospektiver PASS.
- M04: Koinzidenz von Zeitstempeln ist keine Synchronisation; Witness X0004-Luecken (arrival p95 bis 909.4061435 ms) verbatim fuehren.
- M05: Affiner Uhr-Fit t_local = a*t_ref + b mit Unsicherheit in BEIDEN Uhren, Restdiagnostik, Holdout-Teilmenge, Reset-Erkennung.
- M06: Gemeinsame-Uhr-Fehler: Kreuzkovarianz und Jacobian-Term v*delta-t explizit.
- M07: Anregung/Identifizierbarkeit: Rang-Struktur muss Witness entsprechen (konstante Steigung Rang 1, variierende Rang 2, statisch Rang 1).
- M13: Allan-Varianz mit Luecken typisiert verweigert (REFUSED_INVALID_ALLAN_WITH_GAPS); Nichtstationaritaet getrennt gemeldet.

## B. Raum / Referenz-Integritaet (M08-M12)

- M08: SO(3)/SE(3)-Konventionen, Handigkeit, Quaternion-Vorzeicheninvarianz, Winkel-Wrap.
- M09: Eichfreiheiten (Gier/Translation) versus beobachtbare Unterstuetzung (RANK2_TILT_SUPPORTED_YAW_GAUGE).
- M10: Gemeinsame Raum-Zeit-Kalibrierung aus statischen Daten typisiert verweigert.
- M11: Referenzplan (6 +/-g-Lagen) DESIGN_ONLY_NOT_RUN; Vendor-Default nicht rueckfuehrbar.
- M12: Quellen-/API-/Lizenz-Register: nur inspizierte Quellen als geprueft; Blockaden als SOURCE_GAP_EXHAUSTED; ungepruefte Lizenzen als LICENSE_UNVERIFIED; nichts fabriziert.

## C. Unsicherheit und Visualisierung V0.4 (M14-M16, V01-V08)

- M14: Korrekte Ellipsenflaeche A = pi*q*sqrt(det C) mit Witness X0002 verbatim (gemeldet 18.801453113280317 vs korrekt 114.33318578517678, Faktor sqrt_det 6.0810824087005315); Skalierungsinvarianz (beide Achsen s -> Flaeche s^2).
- M15: Finite-Split-Conformal-Rang k = ceil((n+1)*(1-alpha)); k > n -> unbeschrinkaet/Enthaltung, KEIN Clipping; Austauschbarkeitsannahmen benannt.
- M16: Abdeckung + Groesse + Enthaltung, Budget Typ A (Stichprobe) + Typ B (MC-Quantilfehler); 3D-Region getrennt von 2D-Marginal/Projektion/Schnitt.
- V01: VIS-Regression (R48-3-Anker B2 84/84) plus float32-Anzeige-Kollaps als typisierter Praezisionsdefekt.
- V02: Sechs No-op-Labels (FINAL-091..096): Frozen-Score unveraendert, Korrektur prospektiv mit separatem Label (Witness X0003: je 0 geaenderte Pixel in CairoSVG).
- V03: Element-Orakel mit benignen Positivkontrollen und Mutanten; keine reine Globalschwelle (R48-2-Befund Recall 0.976-1.0 bei 97%-Schwelle).
- V04: Fehlende Semantik-/Anzeige-Schicht -> typisiert NOT_RUN, nie RELEASE.
- V05: 2D-Projektion/Marginal/Schnitt als eigene Labels, Einheiten konsistent.
- V06: Stale/UNKNOWN bleibt UNKNOWN, kein stillschweigendes Interpolieren.
- V07: Raster (NOT_RUN_RESOURCE) und numerisches Orakel getrennt; Globalschwelle allein abgelehnt.
- V08: Inertes Rendern: keine Writes auf L0/Posterior/Authority.

## D. IOSO (SO01-SO06)

- SO01: Eigene Baseline quellenexakt (Bytes + Blob-SHA-1), geschuetzte Grenze ohne Gewichtsbehauptung.
- SO02: Gepaarte Arme B0/B1/B2/B3 mit gleichen Grenzen; Holdout-Luecke dokumentiert.
- SO03: Evaluator-Nichttrivialitaet: Kannarie mit falschem Praedikat muss FAIL erzeugen (Schluss des R48-2-mkCheck-Defekts).
- SO04/SO05: X0001-Reparatur als Guard-Mock: kanonische Request-Identitaet, CONFLICT_CHANGED_BODY_SAME_ID, CONFLICT_STALE_RECEIPT_GENERATION, DENIED_PROTECTED_OPERATION, REPLAY_IDEMPOTENT, monotone Generation ueber Rollback hinweg.
- SO06: Retention der eigenen Batterie, Label-Korrektur-Linie erhalten, AUTOMATIC_ADOPTION NO.

## E. NEXUS-IAP V0.1 (PUB01-PUB12)

Alle PUB-Designs werden als lokaler Dry-Run mit synthetischen, inerten Credentials ausgefuehrt (keine Registrierung, kein Live-Push, kein Webhook, keine bezahlten Dienste, keine echten Geheimnisse; der bestehende autorisierte Return-Kanal bleibt unberuehrt): Identitaets-/Uploader-Trennung (PUB01), Kannarie-Geheimnis-Scan (PUB02), Installationstoken-Semantik 1 h/Repo-Scope/kein Branch-Claim (PUB03), Projektions-Gate (PUB04), strikte Base64-Kanonik mit PR500-Negative/PR501-Positive (PUB05), Archivsicherheit (PUB06), HULL-Envelope unabhaengig von Aufrufer-Flags (PUB07), Idempotenz/Konflikt (PUB08), CAS + verlorener ACK -> Readback statt blindem Retry (PUB09), nicht vertraute PRs/Webhook-HMAC + Dedup (PUB10), Offline-Fallback/Widerruf/kein Auto-Start (PUB11), Transport von Wissenschaft getrennt (PUB12).

## F. Auswertung und Siegbedingung

- Ein Design ist PASS nur bei erfuelltem Praedikat mit Witness-Anker oder typisierter Verweigerung; FAIL bei Fehlannahme; NOT_RUN_RESOURCE bei nicht ausfuehrbarer Ressource (Raster, physischer Root, Live-Publishing).
- Runner-Fehler-Semantik: jeder FAIL ist sichtbar (kein unbedingter Produzentenbefund, vgl. SO03-Kannarie).
- Maximal 3 dokumentierte Revisionen je Task; Evaluator frozen; kein Evaluator-/Gewichts-Change.
