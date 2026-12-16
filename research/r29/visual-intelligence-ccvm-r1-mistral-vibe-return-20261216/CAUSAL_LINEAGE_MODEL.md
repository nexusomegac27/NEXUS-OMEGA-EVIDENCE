# NEXUS CCVM — Kausales Lineage-Modell (CAUSAL_LINEAGE_MODEL.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Mandat:** E5/E6-Beitrag (kryptographische Identität, Provenienz), Order Abschnitt 5
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY — alle Aussagen sind Designkandidaten, keine bewiesenen Eigenschaften.

---

## 1. Grundprinzip

Eine Version ist ein Tupel unabhängiger Identitäten (Order Abschnitt III):

```
V_n = (v_n, c_n, r_n, s_n, h_n, m_n, e_n, a_n)
       │    │   │   │   │   │   │   └─ Authorization Identity (Freigabeentscheidung)
       │    │   │   │   │   │   └───── Evidence Identity (Prüfevidenz)
       │    │   │   │   │   └───────── Manifest Identity (dieses Dokument: h_n)
       │    │   │   │   └───────────── Binary Identity (APK-SHA-256)
       │    │   │   └───────────────── Source Identity (Commit/Source Tree)
       │    │   └───────────────────── Research Line (wissenschaftliche Runde)
       │    └───────────────────────── Android versionCode (monoton, numerisch)
       └────────────────────────────── Human Version (Anzeige)
```

Keine dieser Größen ist durch eine andere ersetzbar. Die Manifest-Identität ist
`H_n = SHA256(JCS(M_n))` nach RFC 8785; Manifest-ID und Signatur liegen **außerhalb**
des gehashten Kerninhalts, um zirkuläre Selbstreferenz auszuschließen.

## 2. Graph statt Kette

Historische Befunde (VC22 → VC24 → VC25 Original → VC25 Rebuild → Digital Repair
Candidate → Visual Design Branch) zeigen Verzweigungen. Das Modell ist daher ein
gerichteter azyklischer Graph (DAG) content-addressierter Manifeste:

- **Lineare Historie:** genau ein Parent, gleiche Research Line.
- **Fork:** ein Parent, neue Research Line (z. B. Visual Design Branch).
- **Merge:** mehrere Parents; jede Parent-Referenz muss individuell `BOUND_VERIFIED` tragen.

Die im AXIOM-Adjudikationsdokument dargestellte Abstammung ist ein Architekturbeispiel;
die tatsächliche Abstammung der Originale (VC22/VC24/VC25) ist bis zum vollständigen
Source Reconciliation (**SOURCE_RECONCILIATION_REQUIRED**) nicht belegt.

## 3. Kettenprüfalgorithmus (Spezifikation, nicht Runtime)

```
VERIFY(manifest M, context C):
 1  PARSE        M als striktes I-JSON; doppelte Schlüssel => REJECT (C04)
 2  CANONICALIZE c = JCS(M.core)                    [RFC 8785]
 3  IDENTITY     h = SHA256(c);  prüfe h gegen deklarierte Manifest-ID => sonst REJECT (C02)
 4  SCHEMA       validiere M gegen nexus.ccvm/<schema-const>
 5  PARENTS      für jedes p in M.causal.parent_manifest_ids:
                     lade p aus Registry; fehlt => HOLD (C06)
                     SHA256(JCS(p.core)) == p  sonst => REJECT (C07)
                     p in ancestors(M)         sonst => REJECT (C08, Zyklus)
 6  LINEAGE      fork/merge-Klassifikation; Merge ohne verifizierte
                     Parent-Nachweise => HOLD (C10); Fork ohne
                     Autorisierungsattestierung => HOLD (C09)
 7  ARTIFACT     SHA256(APK) == M.artifact.sha256 und bytes == M.artifact.bytes
                     sonst => REJECT (C01); fehlende Build-Provenienz => HOLD (C16)
 8  AUTHZ        jede Freigabereferenz nur für genau diese Artifact-Identität
                     gültig => sonst REJECT (C11); Signaturschlüsselwechsel ohne
                     gültige Rotation => REJECT (C12)
 9  POLICY       Update-Policy (Monotonie, Metadatenalter) anwenden =>
                     C13/C14
 10 EVIDENCE     Attestierungshistorie append-only prüfen; entfernte
                     Negativbefunde => INTEGRITY_CONFLICT (C15)
 11 VERDICT      PASS | HOLD(<Grund>) | REJECT(<Grund>) | INTEGRITY_CONFLICT
```

**Labormäßig nachgerechnete Referenzwerte** (diese Return, Ordner `CCVM_EXAMPLE_MANIFESTS/`):

| Beispielmanifest | Kanonische Bytes | SHA-256 der JCS-Form |
|---|---:|---|
| EXAMPLE_01_VC25_DRAFT | 1073 | `aff5c681dff7ec0b258f88e89b178d83986d664ccad00194fabb8af68ed3b49b` |
| EXAMPLE_02_VISUAL_BRANCH_FORK | 1005 | `7877c78c942403a1cafe3e429fe64607e61125ffc0bdbc87aae0dbee9ed4b563` |

Gegenprüfung (Schritte 1–2, laborexekutiert): semantisch identisches JSON mit
vertauschter Schlüsselreihenfolge ergibt denselben Digest (C03: PASS), ein
nicht-endlicher Zahlenwert wird verworfen (C05: REJECT). Beide Prüfungen sind
Referenzimplementierungen eines Teilbereichs von RFC 8785 (I-JSON-Teilmenge,
ganzzahlige Werte); eine vollständige JCS-Konformitätsprüfung (Exponentenform,
Unicode-Normalisierung) ist **NOT_EXECUTED**.

## 4. Identitätstrennung

App-Identität (application_id), Build-Identität (artifact.sha256), Forschungsidentität
(research_line, evidence) und Freigabeidentität (attestation) werden in getrennten
Objekten geführt. Eine Freigabe referenziert niemals eine „Version", sondern immer die
explizite Manifest-Identität — das verhindert C11 (Wiederverwendung einer Freigabe
für ein fremdes Artefakt).

## 5. Kurzform und Anzeige

`NXA-VC25-R52.9-<HASH12>` ist ausschließlich Anzeige. Bei Kurz-ID-Kollision
verschiedener Vollhashes ist der Zustand AMBIGUOUS und jede Operation zu verweigern
(C22). Die vollständige Identität bleibt stets der 64-Zeichen-Digest.

## 6. Falsifikationsbezug

Dieses Modell wird durch die Prüfdesigns C01–C08, C10, C22 der
`FALSIFICATION_MATRIX.json` falsifiziert. Keines dieser Designs ist in dieser Runde
gegen reale Originale ausgeführt worden.
