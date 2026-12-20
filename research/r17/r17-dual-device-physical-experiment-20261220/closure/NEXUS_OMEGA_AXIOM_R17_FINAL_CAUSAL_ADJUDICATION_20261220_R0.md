# Ω NEXUS OMEGA — R17 finale kausal-kanonische Adjudikation

**OBJECT:** `NEXUS_OMEGA_AXIOM_R17_FINAL_CAUSAL_ADJUDICATION_20261220_R0`  
**STATE:** `PASS_WITH_MATERIAL_CAVEATS_C1_R17_RESEARCH_CLOSED_R18_LIVE_IMPLEMENTATION_READY`  
**CLAIM_CEILING:** `C1_DESCRIPTIVE_ONLY`  
**CLAIM_PROMOTION:** `NO`  
**CALIBRATION_ADOPT:** `FALSE`  
**BODYTWIN_VALIDATED:** `NO`  
**R17_RESEARCH_PHASE:** `CLOSED`  
**R17_PHYSICAL_VALIDATION:** `NOT_COMPLETED`  
**NEXT:** `R18_INCREMENTAL_LIVE_IMPLEMENTATION_P01_P07`  

## 1. Terminalurteil

R17 wird als Forschungs-, Falsifikations- und Ursachenlokalisierungsphase vollständig geschlossen. Der Stack ist ausreichend, um R18 ohne weitere vorbereitende Expertenrunde als schrittweise Live-Implementierung zu beginnen.

Diese Schließung ist keine Behauptung, dass der physische Bodytwin, die Soft-/Hard-Kalibrierung oder die Capture-Owner-Ursache bereits experimentell bestätigt wurden. Die ausstehenden Laufzeitinterventionen werden als gebundene Abnahmekriterien in R18 übernommen; sie eröffnen keine weitere R17-Runde.

## 2. Unabhängig verifizierter Intake

| Objekt | Bytes | SHA-256 | Ergebnis |
|---|---:|---|---|
| `17_Full.zip` | 3,716,066 | `d9c0e0445e71b9b16eaad926d711af600992ed61b0ca7920d70531d6e404fc0a` | ZIP/Struktur geprüft |
| Mistral-R1-Expertenreturn | 3,501,195 | `1d51e9b4f073e09b355b20eeae8b0c730f0907e9589f27b926d1796b63be8a12` | Sidecar, CRC und Manifest 104/104 PASS |
| R17 Continuation Return | 117,668 | `fc1bbe8227821f861f2f2dce0acdab46962e72d5d1142480e278f3e3e4e2e3e9` | Sidecar, CRC und Manifest 48/48 PASS |
| R17 Final Research Return | 82,994 | `67a908dcb74db4c4ca3f2448de132159284ba5f1f27ec0ae62e7f8d5ca05091e` | Sidecar, CRC und Manifest 35/35 PASS |

Der im Final Return noch offene Vorbehalt `R17_R0_INPUT_STATUS=LOCAL_ZIP_ABSENT` ist durch diese AXIOM-Prüfung geschlossen: Das originale Continuation-ZIP lag im vollständigen Stack vor und wurde unabhängig mit exakt dem erwarteten Digest verifiziert. Hashgleichheit bleibt Integritäts-, nicht Wahrheitsnachweis.

Zusätzlich wurden die gelieferten Referenzroutinen isoliert erneut ausgeführt: P06 blieb 18/18 PASS bei unveränderten Originalen, die Formatprüfung reproduzierte alle vier Alternativen, die Kalibrierzustandsmaschine blieb 9/9 PASS mit `ADOPTION_DENIED`, und die R18-Matrix wurde erneut mit sieben Zeilen erzeugt.

## 3. Kausalkette

1. **R52.2.14-R1** etablierte reproduzierbaren vc30-Build, 453/453 Tests und nicht-destruktive Installation, ließ Capture und physische Kalibrierung aber offen.
2. **R15** lokalisierte Vertrags-, Persistenz-, Packager-, Orakel- und Portabilitätsdefekte und zeigte, dass Ersatzmodelle keine Android/Kotlin-Evidenz ersetzen.
3. **R17-Auftrag** band Dual-Device-, physische, persistente, atomare und sicherheitsbezogene Falsifikation an einen GitHub-vermittelten Ein-Auftrag-Ablauf.
4. **Mistral R1** stellte vc30-Parität auf Pixel und Oppo her, sicherte den nicht-destruktiven Upgradepfad, verglich vc22/vc30-DEX und lokalisierte den funktionalen Bruch auf die Capture-Owner-Orchestrierung.
5. **R17 Continuation** prüfte historischen S001-Datensatz, Negativkontrollen, Persistenz- und Kalibriergrenzen und präzisierte die atomare Gültigkeitsbedingung.
6. **R17 Final Research** ergänzte sieben Zeitanker je Gerät, Persistenzmetadaten, P06 18/18 Referenzfälle, vier konkurrierende Formatdeutungen, neun Kalibrierzustands-Tests, P07-Sicherheitskriterien und die R18-Matrix P01–P07.
7. **AXIOM** verifizierte alle drei Returns, schloss den fehlenden R0-Rehash-Vorbehalt und trennt Forschungsabschluss von physischer Validierung.

## 4. Was Mistral tatsächlich neu bewiesen hat

### Etabliert

- Pixel und Oppo tragen vc30 `1.3.24-r52-2-14-measurement-calibration-r0` mit exakt demselben APK-Digest `75f38ca8582f7588df9678ef24d02ddecedd65dae4145a998355622c7d934022`.
- Pixel wurde ohne Uninstall oder Datenlöschung von vc22 auf vc30 aktualisiert; ein Zertifikatskonflikt lag nicht vor.
- Der vc22-Probe registrierte Sensoren direkt; der vc30-Probe ist nur Consumer des kanonischen Streams und startet dessen Owner nicht selbst.
- vc30 enthält einen kanonischen Startpfad über den Foreground-Service-Owner und verweigert außerhalb dieses Pfads fail-closed.
- Beide vc30-Geräte wurden als `IDLE/no samples` berichtet; der historische vc22-Probe lieferte 3.240 Samples.

### Stark gestützte, aber noch nicht experimentell bestätigte Ursache

`MISSING_CAPTURE_OWNER_LIFECYCLE_ORCHESTRATION` ist der primäre Defektkandidat: Der Consumer wartet korrekt auf den kanonischen Owner, aber der UI-/Lifecycle-Pfad aktiviert oder hält ihn offenbar nicht zuverlässig. Die Erklärung verbindet Binärdifferenz und dual beobachtetes IDLE ohne Rückkehr zur fehlerhaften Mehrfachregistrierung.

### Noch nicht bewiesen

- T01–T06 wurden nicht ausgeführt; deshalb ist die Laufzeitkausalität nicht endgültig bestätigt.
- Gleiche APK-Bytes beweisen keine gleiche Sensorantwort, Systemlast, Retention oder Messqualität.
- Die Persistenzasymmetrie Pixel `1` Datei/12.288 B versus Oppo `9.327` Dateien/3.710.598.059 B ist real als Metadatenbefund, ihre Ursache H01–H06 aber offen.
- Sieben Anker in rund 65 Sekunden erlauben kein belastbares Drift- oder Affinmodell.
- S001 bestätigt 50-Byte-Struktur und Big-Endian-Plausibilität, nicht Quellschema oder physikalische Einheiten.

## 5. Wissenschaftliche Ergebnisse

### Persistenz und Atomizität

Die bisherige Längenprüfung wurde als unzureichend falsifiziert: Ein partieller Datensatz kann auf einer gültigen 50-Byte-Grenze enden. Ab R18 gilt daher:

`V_package = V_hash ∧ V_count ∧ V_sequence ∧ V_schema ∧ V_commit`

P06 bestand 18/18 Referenzfälle auf temporären Kopien. Das ist eine belastbare Spezifikation, aber noch kein Nachweis des realen Android-Writers unter Prozessabbruch, OS-Crash, Restart und Reimport.

### Format

Vier konkurrierende Layouts wurden geprüft. Big-Endian-Zeit, Big-Endian-Sequenz und Big-Endian-Float sind strukturell klar bevorzugt; Feldbedeutung und Einheiten bleiben bis zur Source-to-Binary-Bindung inferiert.

### Kalibrierung

S001 erreicht nur `EXCITATION_INSUFFICIENT`; 9/9 synthetische Zustandsprüfungen bestanden. Es wurden keine Koeffizienten geschätzt oder übernommen. Vor einer Adoption sind je Gerät Modellidentifizierbarkeit, Rang/Kondition, bekannte Referenzen, Temperaturkanal bei Temperaturmodell, Typ-A/Typ-B-Unsicherheitsbudget und unabhängige Validierung erforderlich.

### Zeitbasis

Die Android-Dokumentation bestätigt, dass die angeforderte Sensorrate nur ein Vorschlag ist und die tatsächliche Rate aus Ereigniszeitstempeln bestimmt werden muss. Daraus folgt für R18: Sensorzeitstempel, Host-/Device-Anker, Boot-ID und Prozessgrenzen werden getrennt gespeichert; Wandzeit dient nicht als Ersatz für die monotone Sensorzeit.

## 6. R18: gebundener Live-Implementierungseinstieg

| Reihenfolge | Patch | Verpflichtende Wirkung | Abnahme |
|---:|---|---|---|
| 1 | P01 | kanonischen Owner anfordern/starten/wiederverwenden | T01–T06 auf Pixel und Oppo; genau ein Owner |
| 2 | P02 | explizite Zustände und Fehler statt silent `IDLE` | first-sample, timeout, interruption und recovery beobachtbar |
| 3 | P03 | Lease/Refcount und Nebenläufigkeit | adversarielle Start/Stop/Recreate-Tests; kein zweiter Owner |
| 4 | P04 | Lifecycle-Regressionssuite | Positive/negative Tests und Mutanten am gebundenen Build |
| 5 | P05 | Dual-Device-Bodytwin-Abnahme | Sensorfluss, Zeit, Stop/Restart, Retention, Export/Reimport/Replay |
| 6 | P06 | realer atomarer Writer | Crashpunkte, Hash/Count/Sequence/Schema/Commit, idempotenter Restart |
| 7 | P07 | Credential-/Artefaktsicherheit | CI-Canaries, kein statisches Secret, autorisierte Rotation mit Audit |

P08 bleibt Forschungszweig `CALIBRATION_READINESS`; keine automatische Koeffizienten-Adoption. R18 beginnt mit P01/P02, nicht mit einer breitflächigen Umstrukturierung. Der Single-Capture-Owner bleibt unverhandelbar; eine direkte `SensorManager`-Registrierung des visuellen Probe wird nicht wiedereingeführt.

## 7. GitHub- und Artefaktfundament

- Der 166-MB-R1-Parent bleibt `COLD_CUSTODY`; er ist keine Laufzeitvoraussetzung für Agenten.
- Forschungsagenten erhalten kleine, hashgebundene Evidence Descriptors, Quellpfade, Commit-SHAs und gezielt benötigte Fixtures.
- Große Binärartefakte werden on-demand über Release-/Workflow-Assets geladen und vor Nutzung gehasht; Source-Arbeit nutzt Partial Clone plus Sparse Checkout.
- Buildartefakte sollen über GitHub Artifact Attestations an Repository, Workflow, Commit und Trigger gebunden und vor Verbrauch verifiziert werden.
- Ein Return ist erst abgeschlossen, wenn Vertrag, Artefakte, Sidecar/Attestation, Machine Return und GitHub-Readback konsistent vorliegen.

Damit wird der Antigravity-/Mistral-Vorgang zur Blaupause: ein Auftrag, deterministische Lanes, gebundene Zwischenzustände, ein terminaler Return; keine historische Dateisuche als regulärer Arbeitsmodus.

## 8. Primärquellen des aktualisierten Forschungsstands

- Android Developers, Sensors Overview: https://developer.android.com/develop/sensors-and-location/sensors/sensors_overview
- Android Developers, Foreground-service changes through Android 16: https://developer.android.com/develop/background-work/services/fgs/changes
- GitHub Docs, Artifact attestations: https://docs.github.com/en/actions/concepts/security/artifact-attestations
- GitHub Docs, Build provenance with attestations: https://docs.github.com/actions/security-for-github-actions/using-artifact-attestations/using-artifact-attestations-to-establish-provenance-for-builds
- Git, Partial Clone: https://git-scm.com/docs/partial-clone
- Git, Sparse Checkout: https://git-scm.com/docs/git-sparse-checkout
- BIPM/JCGM, GUM publications including JCGM 100:2008 and 2026 amendment: https://www.bipm.org/en/committees/jc/jcgm/publications

## 9. Ω Abschluss

`R17=CLOSED_AS_RESEARCH_FOUNDATION`  
`PHYSICAL_TRUTH=NOT_PROMOTED`  
`R18=READY_FOR_INCREMENTAL_LIVE_IMPLEMENTATION`  
`CURSOR_PING_PONG=NONE`  
`NEXT_ORDER_MUST_BIND_THIS_ADJUDICATION_AND_P01_P07_MATRIX`

