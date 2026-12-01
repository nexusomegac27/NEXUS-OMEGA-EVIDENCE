# R47-06 GLM-R1 · 05_TIME_AWARE_UKF_SRUKF_CONTRACT — 2026-12-01

Status: ACTUAL (synthetische Verifikation). Zweck: vertragliche Fixierung, wann ein UKF/SR-UKF-Label verdient ist und wie Zeitbehandlung zu geschehen hat. Keine universal convergence claim, keine physische Q/R-Identifikation.

## C-FUS-1 · Zeitvertrag (variable dt)

1. dt ist pro Tick aus tatsächlichen Zeitstempeln zu bestimmen; keine implizite feste Abtastrate.
2. Getypte Verweigerungen (fail-closed): dt≤0 → DT_NOT_POSITIVE; NaN/±Inf → DT_NOT_FINITE; dt>HORIZON_MAX → DT_EXCEEDS_HORIZON. Nachweis: FUS06-03 (r0/rneg DT_NOT_POSITIVE, rnan/rinf DT_NOT_FINITE, rhuge DT_EXCEEDS_HORIZON, rok ACCEPT).
3. Lücken (fehlende Ticks): nur Prädiktion; Kovarianz wächst, Zustandsmittel unverändert; KEIN erfundenes L0-Sample (FUS06-03 gapPredictionOnly=true).
4. Diskretisierung: F(dt)=expm(A·dt); Qd=∫exp(As)LQcLᵀexp(Aᵀs)ds via Van-Loan-Block (Vorzeichen/Reihenfolge gebunden). A=0 ⇒ F=1, Qd=q·dt exakt (a0_qd 0.065 für die Fixtur); Semigroup F(dt1)F(dt2)=F(dt1+dt2) exakt; Gauss-Markov-Fixtur A=−0.7: Van-Loan == analytisch ≤1.11e-16 (FUS06-02). dt→0: Qd(dt)→0 (≤1e-12 bei dt=1e-6).
5. Semigroup und Vorzeichenbindung gelten nur für dasselbe deklarierte Modell; keine Parameter-Substitution zwischen Modellen.

## C-FUS-2 · Kovarianz-Gültigkeit (vor jedem Schritt)

1. Symmetrie prüfen vor PSD (FUS06-11: Dev 0.1 → Symmetrisierung + Flag).
2. Nichtfinite Einträge → NONFINITE_COVARIANCE.
3. PSD (semidefinit, Cholesky erfolgreich) vs. PD (min-EW>0, Jacobi) getrennt berichten; PD für Cholesky erforderlich.
4. Cholesky-Fail → getyptes CHOLESKY_FAILURE; KEIN Blind-Jitter, keine stillschweigende Reparatur.

## C-FUS-3 · UKF-Label-Vertrag

1. Kovarianzform-UKF ist explizit als COVARIANCE_FORM_UKF zu labeln; KEIN SR-Claim (FUS06-09: linearer Fall reproduziert KF-Momente ≤8.7e-12; Fixtur y=x²: SP-Momente vs. MC (Seed 478009) relDev 6.96e-4).
2. „SR-UKF" NUR mit: (a) Householder-QR-Orthonormalisierung der Sigma-Punkte, (b) echtem Cholesky-Update UND Downdate, (c) S untere Dreiecksmatrix mit positiver Diagonale, (d) S·Sᵀ=Zielkovarianz.
   Nachweis FUS06-10: updateDev=downdateDev=6.66e-16, qrDev 7.77e-16, lowerTriPositive=true.
3. Negatives zentrales Gewicht (sign(W0)<0) MUSS den Downdate-Pfad nehmen — ein Filter ohne Downdate-Fähigkeit ist kein SR-UKF.
4. Downdate bis nahe Singularität → getyptes NON_PD_FAILURE, fail-closed (FUS06-10).
5. Mutanten-Detektion: „Kovarianzform + Cholesky-Refraktorisierung als SR gelabelt" wird am fehlenden Downdate-API erkannt (DOWNDATE_NOT_SUPPORTED, Toleranz 0 am Label-Check).

## C-FUS-4 · Konsistenz-Berichterstattung

1. NIS (pre-update) und NEES (posterior, mit wahrem synthetischem Zustand; marginal vs. joint Dimensionen gelabelt) getrennt.
2. Mean-Tests allein sind unzulänglich: Verteilungstest (Tail-Fracs) + Whiteness-Test (Innovations-Autokorrelation) + Coverage über unabhängige Läufe sind Pflicht (FUS06-12; Counterexample NIS≡1).
3. Gating: Pre/Post-Populationen getrennt zählen; abhängige Zeit nicht als iid poolen.
4. Kalibrierlage: korrektes Modell im 95 %-CI um 0.95 (.95008); Überzogenheit erkennbar (.74773).

## Geltungsbereich und Grenzen

- Gilt für synthetische lineare/aufgebohrte nichtlineare Fixtures; SO(3)/Attitude nur mit validiertem Manifold-Frame + Retraction + Tangential-Kovarianz, sonst scoped Euclidean (hier nicht angetastet).
- Keine Aussage über universelle UKF-Konvergenz; keine physische Q/R-Identifikation (PHYSICAL_Q_R NOT_ESTABLISHED, NIS/NEES physisch NOT_COMPUTED).
- Referenzen: Van Loan (DOI 10.1109/TAC.1978.1101743, bibliografischer Anker, Volltext nicht auditiert), van der Merwe/Wan (DOI 10.1109/ICASSP.2001.940586, bibliografisch + offene Review-Implementierung PMC9899490 gesichtet; keine importierte Implementierung), Piché (DOI 10.1002/acs.2571, NIS-Online-Tests ohne wahren Zustand; kein Mean-only-Zertifikat), Cros et al. (arXiv 2403.03543, 2501.07915).
