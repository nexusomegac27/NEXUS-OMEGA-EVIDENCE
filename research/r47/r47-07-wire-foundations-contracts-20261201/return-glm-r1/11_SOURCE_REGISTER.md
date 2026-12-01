# 11_SOURCE_REGISTER — R47-07 (GLM-R1-Lane) — 2026-12-01

## Primärquellen dieser Runde (Order-/Intake-Seite)

| ID | Quelle | Rolle |
| --- | --- | --- |
| S01 | AXIOM R47-06 Zwischenadjudikation (Operator-Upload, 2026-12-01, 19675 B, SHA-256 5aaa373b…484e, MD5-Gegenprobe 9147e953…d289) | wissenschaftliche Direktive (Abschnitt 8) + Statusblock |
| S02 | Operator-Direktive 2026-12-01 ("R47-7 kausal-kanonisch", vollständige Bearbeitung + ZIP-Zustellung) | Autorisierung (D-ORDER) |
| S03 | R47-6-Return, Branch `r47-06-return-glm-r1` (EVIDENCE-Repo), 17/17 Dateien hash-verifiziert | Regression/Bindings |
| S04 | R47-5-Return, Branch `r47-05-return-glm-r1`, 99_SHA256SUMS.txt | Kette (prereg 1343cfb6…, results 4f440fb0…, seal c5d2ba2d…) |
| S05 | Custody-Repo @ commit 45594ef (nur lesend referenziert; R47-07-Verzeichnis nicht vorhanden) | Order-Root-Kontext (R47_07_ORDER = NOT_ISSUED) |

## Fachquellen (inspiziert)

| ID | Quelle | Relevanz |
| --- | --- | --- |
| S10 | [van der Merwe & Wan 2001, The Square-Root Unscented Kalman Filter for State and Parameter-Estimation, IEEE ICASSP 2001](https://www.semanticscholar.org/paper/The-square-root-unscented-Kalman-filter-for-state-Merwe-Wan/ac3ccaf58ba543fd8d7b787cf939e55345b1659f) | SR-UKF-Referenzarchitektur (QR + Cholesky-Update/Downdate) |
| S11 | [Van Loan 1978, Computing integrals involving the matrix exponential, IEEE Trans. Autom. Control 23(3):395-404](https://www.semanticscholar.org/paper/Computing-integrals-involving-the-matrix-Loan/6ceff7123e7e666c271a85b161e7993789dffb9d) | diskretes Prozessrauschen Qd aus der Blockmatrix |
| S12 | [Carlson 1973, Fast triangular formulation of the square root filter](https://www.semanticscholar.org/paper/Fast-triangular-formulation-of-the-square-root-Carlson/090989ac3bacf307e3bf7e9a22e145506d9af9b0) | Square-Root-Filter-Tradition, Dreiecksfaktoren |
| S13 | [Quantitative Verification of Numerical Stability for Kalman Filters (FM 2019)](https://www.prismmodelchecker.org/papers/fm19kf.pdf) | Joseph-Form vs. einfache Subtraktion: numerische Stabilität |
| S14 | [JPL IPN Progress Report 42-233, Square-root formulas for Kalman filter, information filter, and RTS smoother](https://ipnpr.jpl.nasa.gov/progress_report/42-233/42-233A.pdf) | Square-Root-Formeln für KF/IF/RTS |
| S15 | [Van Loan 1978, Volltext-PDF](https://www.olemartin.no/artikler/vanloan.pdf) | Primärtext der Blockmatrix-Methode |

## Vertrauensketten-/Vertragskontext

| ID | Quelle | Relevanz |
| --- | --- | --- |
| S20 | [TUF-Spezifikation v1.0.37, Release](https://github.com/theupdateframework/specification/releases/tag/v1.0.37) und [Spezifikationstext (Stand 2026-10-08)](https://github.com/theupdateframework/specification/blob/HEAD/tuf-spec.md) | Fail-Closed-Update-Semantik, Rollback-Schutz |
| S21 | in-toto / SLSA-Provenance-Spezifikationen (search-verifiziert, nicht voll inspiziert) | Maschinenlesbare Nachweisketten (Vorbild für WIRE07/1) |
| S22 | Open Policy Agent (OPA)-Dokumentation (search-verifiziert, nicht voll inspiziert) | Policy-as-Code als Autorisierungsmuster (AB07-Grants) |

## Quarantäne (nicht verwendet)

| ID | Objekt | Grund |
| --- | --- | --- |
| Q01 | Produktive Agent-Border-Live-Oberfläche | ausdrücklich nicht geprüft/verändert (AXIOM-Grenze) |
| Q02 | Synthetische LLM-Wirksamkeitsaussagen | NOT_ESTABLISHED; keine Claim-Aufstufung |
| Q03 | Physische Q/R-Identifikation, physische NIS/NEES | NOT_ESTABLISHED / NOT_COMPUTED |
