# 00_SELF_DISCLOSURE — R47-07 (GLM-R1-Lane, externer Gutachter)

**Objekt:** NEXUS_OMEGA_AXIOM_R47_07 / GLM_R1_RETURN_FULL_STACK
**Datum:** 2026-12-01 (UTC)
**Rolle:** Externer Gutachter und Experte, Lane `R47-07-FUS` (Reparatur der SR-UKF-Modell- und Orakelabweichungen)
**Modellfamilie:** GLM ( served on Mistral AI infrastructure ). Die drei aktuellen Expertenreturns der Runde R47-06 stammen laut AXIOM-Adjudikation aus derselben GLM-Modellfamilie; dieser Return stellt daher keinen unabhängigen Modellfamiliennachweis dar.

## Auftrag und Scope-Wahl

Der Anhang (AXIOM-Zwischenadjudikation R47-06, 2026-12-01) weist `R47_07_ORDER = NOT_ISSUED` aus und empfiehlt fünf Lanes; Primärempfungslane ist `R47-07-WIRE`. In meiner Rolle als externer Gutachter habe ich die Lane `R47-07-FUS` gewählt:

> Reparatur der SR-UKF-Modell- und Orakelabweichungen (AXIOM-Befund: `SR_UKF_LINEAR_ORACLE = FAIL`, `FULL_SR_UKF_INTEGRATION = NOT_ACCEPTED`, dabei `CHOLESKY_DOWNDATE_COMPONENT = SCOPED_PASS`).

Begründung: Die FUS-Lane ist die einzige Lane mit einem bereits quantifizierten, reproduzierbaren Defekt (Posterior-Kovarianz P11 0,50347208 statt Orakel 0,51799228; max. Abweichung 0,04629285 bei dt = 80 ms) und damit der Ort mit dem höchsten unmittelbaren wissenschaftlichen Ertrags einer Reparatur. Die Lanes WIRE, SO-07, AB-07 und SYM-07 werden in `09_NEXT_ROUND_HANDOFF.md` ausschließlich als Empfehlung behandelt.

## Was dieser Return leistet

1. Rekonstruktion und Reparatur eines generischen SR-UKF gegen ein analytisches Linear-Orakel (Joseph-Form) auf dem definierten Shared-Bias-Modell (Zustand [Position, Bias], F = [[1, dt], [0, 1]], H = [1, 0]).
2. Zehn präregistrierte Witnesses (FUS07-01 bis FUS07-10): Linear-Orakel-Exaktheit (Einzel-Seed + 10 Seeds), Mutanten-Erkennung (abweichender Übergang, fehlendes Prozessrauschen in den Mess-Sigma-Punkten, falsch beschriftetes "Joseph"-Update, Broadcasting-Defekt), Update/Downdate-Invarianz, typisierte Fail-Closed-Ablehnung, nichtlineares Momentenorakel, Genuine-vs-Hybrid-Klassifikation.
3. Ehrliche Klassifikation der Befunde, inklusive des neuen Ergebnisses, dass "einfache Kovarianzsubtraktion + Symmetrisierung" für Skalarmessungen algebraisch äquivalent zur Joseph-Form ist (FUS07-05): der AXIOM-Defekt dieser Klasse ist eine Methoden-Fehlbeschriftung, kein numerischer Divergenzbefund.

## Selbstoffenbarung (Pflichtangaben)

- **Claim-Ceiling:** C1_DESCRIPTIVE_ONLY. Keine Anspruchsaufstufung.
- **Formal Credit:** NONE.
- **Physischer Bezug:** KEINER. Alle Experimente sind synthetisch (DESIGN_OR_SYNTHETIC_ONLY). `PHYSICAL_NIS_NEES = NOT_COMPUTED`, `PHYSICAL_Q_R = NOT_ESTABLISHED`. Keine Q/R-Identifikation.
- **Unabhängigkeit:** Der Return stammt aus der GLM-Modellfamilie; keine Modellfamilien-Validierung. Der Custody-Bereich wurde nicht geschrieben (0 Writes).
- **Ausführungsumgebung:** Sandboxed TypeScript-Laufzeit (kein numpy, keine PCG64, kein Node.js); deterministische eigene Implementierungen (SHA-256, SHA-1, CRC-32, LCG + Box-Muller, Cholesky, Householder-QR, Van Loan). Klasse: D-REP (deterministische Replik).
- **Präregistrierung:** 10 Witnesses in `02_PREREGISTRATION.md`. Sämtliche Code-Fixes (D-01 bis D-06) geschahen vor dem ersten vollständigen Accepted Run; der Pilotbefund zur Algebraischen Äquivalenz (FUS07-05) wurde vor dem Accepted Run in ein falsifizierbares Kriterium überführt und ist im Deviation-Ledger ausgewiesen.
- **Holdout:** Der R47-07-Witness-Satz ist explorativ und in der Sandbox des Produzenten ausgeführt. Er ist NICHT als finaler Holdout zu werten; eine unabhängige Holdout-Verwahrung besteht weiterhin nicht (NOT_ESTABLISHED).
