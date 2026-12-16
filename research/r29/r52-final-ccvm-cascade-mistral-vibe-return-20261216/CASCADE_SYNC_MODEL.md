# CASCADE_SYNC_MODEL.md

**Objekt:** NEXUS_OMEGA_AXIOM_R52_FINAL_CCVM_CASCADE_RETURN_MISTRAL_VIBE_R0
**Auftrag:** Abschnitt 4 — CASCADE Research Candidate, Qualifikation in isolierten synthetischen Testkörpern
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY — CASCADE ist DESIGN_ONLY; keine operative Instanz, kein Node, keine Runtime.

---

## 1. Vier Synchronisationsklassen (nicht vermischbar)

| Klasse | Gegenstand | Mechanismus | Laborkörper |
|---|---|---|---|
| S1 — Artifact Sync | ZIPs, APKs, wissenschaftliche Originale | SHA-256 Content Addressing, `Δ(A→B) = I_A \ I_B` | labexekutiert |
| S2 — Causal Sync | Manifest-Abstammung, Ereignisordnung | DAG + Lamport-Zähler `L(e)=1+max L(p)` | labexekutiert |
| S3 — State Sync | Statusprojektionen, Arbeitsstände | idempotente Events, selektive CRDTs | labexekutiert |
| S4 — Physical Time Sync | Pixel-/OPPO-Messzeit | metrologisches Modell `t_B = α·t_A + β + ε` | DESIGN_ONLY, keine Messdaten |

Identischer APK-Hash ≠ synchronisierte Messzeiten; guter Zeitabgleich ≠ gleicher
Softwarestand. Die Klassen bleiben getrennt — für S4 existiert in dieser Return
kein einziges Messdatum, und α/β/ε dürfen nur aus Referenzmessungen mit
Unsicherheiten geschätzt werden, niemals aus der CCVM-Historie.

## 2. Content-addressed Artifact Inventory (S1)

Laborkörper `lab/cascade_lab.py` Abschnitt 1 (synthetische Artefakte):

- Objekte liegen unter `objects/sha256/<2-Zeichen-Präfix>/<64-Hex>`; Dateinamen
  sind Aliase, Identität ist der vollständige Digest.
- **S25 (Positivzwilling geprüft):** identische Bytes unter anderem Namen
  erzeugen genau ein Objekt (einziger Determinismusgewinn: keine doppelte Speicherung).
- **S26:** gleicher Name, unterschiedliche Bytes → getrennte Identitäten.
- **Evidence-Delta:** zwischen zwei Inventaren werden nur tatsächlich fehlende
  Objekte übertragen; im Labordurchschnitt 1 von 3 Objekten. Auf den konkreten
  NEXUS-Fall angewendet (Visual Foundation 949.922 B + Visual Order 6.387 B +
  R52_FINAL Order 7.165 B = 963.474 B): sobald beide Instanzen verifiziert
  besitzen, ist die erneute Nutzübertragung dieser Originale rechnerisch 0 B;
  Metadaten/Receipts verursachen weiterhin Overhead.

## 3. CRDT-Eignungsklassen (S3)

G-Set-Vereinigung über Artefakthash-Mengen ist kommutativ, assoziativ und
idempotent — **labexekutiert**. Eignung nach AXIOM-Tabelle übernommen:

| Datenklasse | Eignung | Regel |
|---|---|---|
| Artefakthash-Mengen | Hoch | automatischer Union-Merge zulässig |
| Unveränderliche Forschungsereignisse, Receipts | Hoch | append-only Event-Log |
| Quellenregister, vorläufige Bewertungen | Bedingt | Merge nur als Projektion, nicht als Wahrheit |
| Operator-Freigaben, Kalibrierentscheidungen, wissenschaftliche Widersprüche | **Keine automatische Auflösung** | beide Ereignisse bleiben erhalten; Autorität wird separat geprüft |

Labordemonstration: AXIOM-REJECT und Fremd-ACCEPT bleiben als zwei Ereignisse
erhalten; es entsteht kein „Mittelzustand".

## 4. Kausale Zeit (S2)

- Lamport-Zähler über den synthetischen DAG (root → a,b → merge): Stufen 1/2/2/3.
- **Zykluserkennung:** x↔y wird als CYCLE abgewiesen (C08-Äquivalent, S2).
- **S29:** Kind vor Parent → `HOLD` (MISSING_PARENT), keine Teilintegration.
- Der Zähler unterstützt die dokumentierte Ereignisordnung; er beweist **nicht**,
  dass ein Vorgang zu einem physikalischen Zeitpunkt stattfand (RFC 3161 bleibt
  die Zeitverankerung).

## 5. Transfer-Zustandsmaschine und Wiederaufnahme

`AUTOMATION_STATE_MACHINE.json` kodiert DISCOVERED → TRANSFER_REQUESTED →
RECEIVED_UNVERIFIED → BYTE_VERIFIED → MANIFEST_VERIFIED → DURABLY_COMMITTED →
RECEIVER_ACK. Labornachweise (Abschnitt 5 des Prüfkörpers):

- **S27:** Unterbrochene Zustellung erzeugt keinen vorzeitigen ACK (Log-Eintrag
  `RETRY_AFTER_TRANSFER_INTERRUPTED`, kein ACK in Attempt 0).
- **S28:** Wiederholtes Zustellereignis → `IDEMPOTENT_ACK` (Schlüssel = (Objekt, Bytes)).
- **S31:** ACK ohne Persistierung wird vom Verifier abgelehnt — die Automation
  erfindet niemals die Empfangsbestätigung des Empfängers.
- **S32:** Persistierung vor ACK; nach „Absturz" sind Receipts aus den
  persistierten Bytes ableitbar (Receipts = Funktion der Bytes, Neuberechnung beim Boot).
- Zustellstrategie: **wiederholbare Zustellung mit idempotenter Verarbeitung**
  statt unbelegter Exactly-once-Garantie; transaktionale Outbox als
  Implementierungsmuster (CCVM-5-Phase, separat freizugeben).

## 6. Konflikt- und Stale-Verhalten

- **S30:** zwei konkurrierende Branches bleiben beide erhalten, Konflikt sichtbar.
- **S34:** ohne frischen Checkpoint ist eine Projektion STALE/UNKNOWN, niemals stillschweigend aktuell.
- **S35:** revidierte Prüfentscheidungen bleiben append-only in der Historie.
- **S36:** Übergang trotz fehlender Freigabe → REJECT.
- **S33:** manipuliertes Delta-Inventar → fehlende Evidenz wird beim Inventarabgleich
  sichtbar (fehlende Objekte sind nach Δ-Berechnung auffällig; Prüfkörper verweigert
  ACK für unvollständige Deltas).

## 7. Redundanzvermeidung

Auftragsfingerabdruck `K_task = SHA256(JCS{order, inputs, policy, scope})`:
gleicher Auftrag mit umsortierten Eingaben → identischer Fingerabdruck →
Idempotenz (`DEDUP`); geänderter Scope/Policy → neuer Fingerabdruck → legitime
Neuausführung. Laborexekutiert (Abschnitt 4). Damit entfällt die wiederholte
Gesamtausführung bei unverändertem entscheidungsrelevantem Zustand (Order Abschnitt IX).

## 8. Grenzen

Alle Ergebnisse stammen aus **synthetischen Laborkörpern** (LAB_SYNTHETIC_EXECUTED).
Kein Produktions-Datenfluss, keine TwinLab-Daten, keine Gerätezeitmessung, keine
Governance-Automatisierung. Die CRDT-Eigenschaften gelten unter den deklarierten
Annahmen (reine Mengenoperationen); das schließt byzantinisches Fehlverhalten
nicht aus (Jacob et al. — Equivocation — bleibt Forschungskandidat bis zur
Volltextprüfung).
