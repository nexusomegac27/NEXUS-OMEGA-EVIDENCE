# R46-8 Limitationen und Divergenzen — GLM-Lane R1 (Vibe/GLM)

## A. Deklarierte Divergenzen (alle vor Ausführung im Prereg eingefroren)

- **D01** — Kein Python in der Laufzeitumgebung: 05_REFERENCE.py als exakter TypeScript-Port (makeRefRunner) nachgebildet; Ziel war Digest-Gleichheit des öffentlichen Snapshots (0322b647…), erreicht.
- **D02** — Kein SQLite: Transaktionsspeicher als journal-staged In-Memory-Store mit begin/insert/commit/rollback nachgebildet; WAL/Synchronous-Level modelliert, kein echter Dauerhaftigkeitstest.
- **D03** — Kein Netz: Transport (ACK-Verlust, 304-Revalidierung) modelliert; keine echte HTTP-Loopback-Schleife.
- **D04** — Kein Java/Kotlin/Browser: Cross-Laufzeit-Parität typisiert NOT_RUN (R8-P02 → PARTIAL).
- **D05** — Keine R21-Kalibrierung: historisches Aggregat bleibt PRESERVED_NOT_RECALIBRATED; NIS/NEES typisiert NOT_COMPUTED (W-E5).
- **D06** — Van-Loan-Vergleich zu AXIOMs scipy-Matrix als numerischer Vergleich mit exakt berechneter Referenz; Ergebnis siehe Befund B2 unten.

## B. Materielle Befunde mit Behauptungsgrenze

- **B1 (R8-P01-Kette):** Die exakte Qd-Referenz für A=[[0,−1],[0,0]], Qc=1e-6·I, dt=0.01 ist qb·(dt+dt³/3)=1.0000333333333333e-8 mit Cross-Term ∓5e-11. Dreifach verankert: Reihen-Expm (W-A1, ≤1e-15 rel), analytisches Integral, Simpson-Quadratur (Residual 4.5e-22).
- **B2 (D06-Ergebnis, korrigiert):** AXIOMs berichtete scipy-Matrix (1.0000333333333334e-8) stimmt mit der exakten Referenz überein (rel. Abweichung 1.65e-16, d. h. Float-Rauschen). Der frühere Entwurf dieser Lane enthielt die Erwartung, die scipy-Qd00 weiche „um ~3.33e-11 (≈100× Kopplungsterm)“ ab — diese Erwartung ist **widerlegt**; sie beruhte auf einem fehlerhaften Referenzkonstantwert (1.0000000033e-8), der den Kopplungsterm qb·dt³/3 = 3.333e-13 faktisch nicht enthielt. Der Vorzeichenbefund (negativer Cross-Term korrekt, Φ@U-Defekt abzulehnen) bleibt unverändert und wird bestärkt.
- **B3 (W-E4):** Geteilte Komponenten kompensieren nur bei identischer Uhr-/Mapping-/Gain-Bindung: matched ρ=0.0092 (≤0.05), Gain-Element 1.05 statt 1 in der geteilten Bindung ρ=0.9665 (>0.3). Design-Parameter (σ_C=100, σ_E=1, σ_Ref=0.1) sind im Zeugen dokumentiert.
- **B4 (W-E3):** Selektierte NIS-Mittel nach Gate τ=9.210340372: 1.90407 vs. Theorie 1.90697 (relErr 0.15 % ≤ 1 %), postCount 198045 ≥ 0.985·M.

## C. Runner-Korrekturen vor Erstbefund (V1 → V2, alle vor Ergebnisfestlegung der betroffenen Zeugen)

Der Runner V1 enthielt Implementierungsfehler, die durch die eigenen Zeugen aufgedeckt wurden. Alle Korrekturen richten die Implementierung auf den **eingefrorenen Prereg**; kein Schwellwert und keine Erwartung wurde nach der ersten Ausführung gelockert oder verschärft:

1. cholesky: Zeilen-Zugriffsfehler (L[i][k]/L[j][k] vor Push) → r[k]-basierte Korrektur.
2. W00: zerbrochener 448×„a“-Vektor (Syntaxgerüst statt Vergleich) → korrekter FIPS-konformer Digest 8984f047… (mit unabhängig zweiter SHA-256-Implementierung gegengeprüft).
3. W-A3: additiver „Verträglichkeitstest“ mit fehlerhafter Skalierungsrekonstruktion → Integralidentitätstest per Quadratur (Prereg: „Qd muss integralidentisch sein“).
4. W-A7: Defektvergleich NaN-sicher; Schwellwert an Prereg (>1e-6) angeglichen.
5. Parser: NaN-Literal (Großbuchstabe N) → NONFINITE; führende Null (01) und Vorzeichen (+1) → NUMBER_FORMAT.
6. projectL3: Top-Level-Guard lieferte fehlerhaftes Formular ({bad} statt {status,code}); private/raw-Felder nun gemäß Prereg rekursiv ENTFERNT statt global abgelehnt; Entfernungsproof im Test.
7. W-B6: Korpus auf 43 Fixtures erweitert (Prereg: ≥40); Kriterium auf Prereg-Formel (0 unerklärte Abweichungen) angeglichen.
8. W-C2: inhaltsleere Konflikt-Probe „|| true“ entfernt, ehrlicher CONFLICT-Nachweis im eigenen frischen Store.
9. W-D1: Szenarioaufbau korrigiert (erster Abruf füllt Cache mit 200; dann 304).
10. W-D3: Klassenabdeckung durch Konstruktion (alle 6 Klassen werden now erzwingend erzeugt und geprüft).
11. W-E3: Doppelnormalisierung von u entfernt (u = rand()).
12. W-E4: Kompensationsdesign an Prereg angepasst (gemeinsame Bindung; Mismatch im Gain-Element → gemeinsamer Restanteil).

## D. Was diese Rückgabe NICHT ist

- Keine Produktion, kein Gerät, kein ADB, kein APK-Install, kein WWW-Schreibzugriff, kein Merge.
- Keine physische Metrologie, kein neuer Sensorcapture, keine Kalibrierung.
- Kein formalGate-Guthaben; do_not_sum; C1_DESCRIPTIVE_ONLY.
- Cursor-Übergabe verboten bis operatordeklarierter R46-9-Closeout.
- Historische Haltedaten (physical14 0/14, canonical_negative 0/24, quorum 0/3, full_science 0/10, ALT_D ACTIVE, E23 HOLD, W1/B01–B05 OPEN) unverändert übernommen.
