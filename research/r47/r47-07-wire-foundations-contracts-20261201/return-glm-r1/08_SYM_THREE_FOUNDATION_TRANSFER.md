# 08_SYM_THREE_FOUNDATION_TRANSFER — R47-07 (GLM-R1-Lane) — 2026-12-01

## Prinzip

G_SYM = G_FUS ∧ G_SO ∧ G_AB ∧ G_AUTH — strikte Konjunktion, keine Mittelung, keine Kompensation eines Gate-Ausfalls durch andere Gates. (G_AUTH bezeichnet die Adoptionsautorität, getrennt von der Kandidatenmechanik.)

## Accepted-Run-Ergebnisse (4/4 PASS)

| Witness | Befund |
| --- | --- |
| SYM07-01 | Positivpfad: Kandidatin besteht FUS-Orakel (Δ = 2,8e-17), SO-Envelope, AB-Gates; K3-Autorität → BLOCKED mit `ADOPTION_NOT_AUTHORIZED`; K4 → `CANDIDATE_RECEIPT_VERIFIED`. Adoptionsautorität ist von der Kandidatenvalidität getrennt. |
| SYM07-02 | AXIOM-Kerndefekt geschlossen: `SCIENTIFIC_VERDICT = PENDING` + gültige Signatur → DENY (`SCIENTIFIC_VERDICT_REQUIRED`); AND-Semantik über alle 16 Gate-Kombinationen verifiziert. |
| SYM07-03 | FUS-Mutant (falscher Zustandsübergang) → Gesamtvotum BLOCKED, obwohl der Gate-Mittelwert 0,75 eine Schwellenprüfung bestehen würde — keine Mittelung. |
| SYM07-04 | End-to-End: je eine Mutation in jedem der vier Gates → jeweils BLOCKED (Gründe: FUS_ORACLE_DEVIATION, OUT_OF_SCOPE, SIZE_MISMATCH, ADOPTION_NOT_AUTHORIZED); Positivpfad → Receipt; Kostenclaim strikt (SO07-05-Bindung). |

## Bewertung und Grenzen

Die Symbiose ist damit als durchgängige, falsifizierbare Prüfkette materialisiert: wissenschaftliche Gültigkeit (FUS), Vertrags-/Scope-Gültigkeit (SO/WIRE), Grenzintegrität (AB) und Autorität (AUTH) werden konjunktiv durchgesetzt; ein einzelner Gate-Fail blockiert die Gesamtkette nachweislich. Was weiterhin NICHT gezeigt ist: ein tatsächlicher LLM-Lern- oder Effizienzvorteil in Produktion (NOT_ESTABLISHED), unabhängige Holdout-Verwahrung (Custodian NOT_ESTABLISHED) und eine Gültigkeitsaussage über die produktive Live-Oberfläche (nicht geprüft).
