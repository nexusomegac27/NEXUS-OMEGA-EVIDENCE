# 07 · ADAPTER-SPEZIFIKATIONEN — Version A · MISTRAL/VIBE · R52_2_6

Zweck: Präzise, implementierungsreife Schnittstellenspezifikationen für die Teile des Systems,
deren Quelltext diesem Agenten nicht zugänglich ist (SOURCE_GAP). Jeder Adapter ist so
spezifiziert, dass AXIOM oder ein autorisierter Agent ihn direkt implementieren kann, ohne
Designentscheidungen zu erfinden. Keine spekulative Neuschreibung vorhandener Modelle
(Auftragsregel: „Missing actual model = explicit source gap plus precise adapter and tests“).

## AD-1 · SR-UKF-Bindung (Bereich C)

- **Erforderliche Quellsymbole:** `f` (Prozessfunktion), `h` (Messfunktion), `Q` (Prozessrauschen),
  `R` (Messrauschen), nativer Call-Pfad (JNI/NDK-Einstiegspunkt), Übergabedatenlayout.
- **AdapterSchnittstelle:**
  ```
  interface FusionModel {
    State predict(State s, Duration dt)            // f, checked dt >= 0
    Measurement observe(State s)                  // h
    Covariance processNoise(State s, Duration dt) // Q(dt)
    Covariance measurementNoise(Measurement z)    // R
  }
  ```
- **Vertragspunkte:** `dt = 0` (gleiche T0) → Identitätsprädiktion, keine Q-Akkumulation;
  NEES nur mit Ground Truth (sonst verboten); keine Fixed-Lag-Rollouts.
- **Tests:** Gleichheit gegen historische Referenzläufe (sobald Quell-/Referenzbytes zugänglich);
  Determinismus über Chunk-Zerlegungen (T-C4-Orakel).

## AD-2 · T18-Rohdaten-Replay (AXIOM-intern)

- **Erforderliche Quelle:** T18-Rohbytes (privat; AXIOM macht exaktes Replay intern).
- **AdapterSchnittstelle (Leseseite für Agenten):** nur Digests + DispositionsMaßnahmen,
  keine Rohbytes: `replayReceipt(t18_chunk_id) -> {identity_set, byte_digest, disposition}`.
- **Vertragspunkt:** Agentenseitig existiert der Adapter nur als Empfänger von Receipts;
  Rohbytes verlassen die Verwahrung nicht.

## AD-3 · Autoritative Persistenz vs. Test-Backend (Bereich D)

```
interface DurableStore {
  CommitOutcome commit(Record r)   // COMMITTED | DEFINITELY_FAILED | UNKNOWN_OUTCOME
  Optional<Record> readByIdentity(Identity I)   // ausschließlich durable Lesung
  TerminalState terminalState()
  boolean insertGuardActive()      // DB-Ebenen-Terminal-Fencing nachweisbar
}
```
- **Vertragspunkt:** Test-In-Memory-Backend implementiert dasselbe Interface, aber alle
  Erfolgbelege tragen die Marke `TEST_ONLY`; Persistenzbelege sind ausgeschlossen.

## AD-4 · Kalibrier-Kern (Bereich E)

- **Erforderliche Quellsymbole:** historische QR-Routine (SpaltenPivotisierung/RangAufdeckung),
  Golden-/Noisy-Fixture-Dateien, historische ToleranzKonstanten.
- **AdapterSchnittstelle:**
  ```
  interface AccelCalibration {
    Calibration solve(ReferenceSet ref)   // a_m = M·v + b + e, row-major theta12
    ConditionReport condition()           // sigma_max/sigma_min der skalierten Matrix
    Covariance12 uncertainty()            // endliche symmetrische PSD
  }
  ```
- **Vertragspunkte:** keine Adaption (CALIBRATION_ADOPT = FALSE); TransponierungsMutante muss
  fehlschlagen (T-E3); Extreme bis 1e308 endlich (T-E4).

## AD-5 · F0-Kriterien-Crosswalk (Bereich F)

- **Erforderliche Quelle:** Original-F0-Gate-Kriterien (criterion_ref, aktuell 12/12 null).
- **AdapterSchnittstelle:** Tabelle
  `{gate_id, original_criterion_source, exact_criterion, verifier_command, gap_note}` je Gate;
  Verbot erdachter Schwellen; Lücken bleiben GAP.

## AD-6 · VersionsRegister-Zugriff (Bereich F)

- **Erforderliche Quelle:** aktuelles 36-Artefakte-Register (Konsolidierungsvorschlag).
- **AdapterSchnittstelle:** `appendOnlyRegister { reserve(artifact_id, variant) -> reservation_id;
  bindIdentity(reservation_id, sha256) }`; OriginalIdentität getrennt von Reservation/Status;
  append-only per KonstruktionsNachweis.

## OffenCodec-Notiz (Bereich B)

Kein universeller Endianness-Decoder. NXF1-Versionierung als eigenständige, explizit
versionierte Syntax; Legacy-50-Byte-Signed-BE unverändert; strikte Neuaufnahme verwirft
Flags 2–255. Historische Bytes bleiben bitidentisch.
