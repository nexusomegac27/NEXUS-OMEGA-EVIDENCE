# 01_SOURCE_LEDGER · R51.3 Experten-Return

Jede Zeile: Objekt, Bytes, SHA-256 (falls Bytes vorlagen), Prüfweg, Ergebnis, Grenze. „NOT_VERIFIABLE_HERE“ bedeutet: Hash notiert, aber Bytes waren bei diesem Gutachter nicht vorhanden.

## A · Paket R51_3 und seine Bestandteile (Bytes lagen vor)

| Objekt | Bytes | SHA-256 | Prüfweg | Ergebnis |
|---|---:|---|---|---|
| `NEXUS_OMEGA_R51_3_…_R0.zip` | 37854 | `c70767bd1a9e1a71ade98513b231251afd5dfbcdd3d00bd64c77965cba187864` | eigener Hash gegen getrenntes Sidecar | MATCH |
| Manifest `SHA256SUMS.txt` | 1216 | — | 14 Einträge einzeln nachgehashed | **14/14 MATCH** |
| `00_AUFTRAG.md` | 4855 | `ed1054a7990bf673…` (Manifest) | Manifest-Abgleich | MATCH |
| `01_URHEBERPFLICHT.md` | 3189 | `6f7aa331920d5446…` | Manifest-Abgleich | MATCH |
| `02_VERSUCH.md` | 4979 | `a9b689c1ff1d0feb…` | Manifest-Abgleich | MATCH |
| `03_PRUEFMATRIX.md` | 5002 | `aa699d04ae0fbad6…` | Manifest-Abgleich | MATCH |
| `04_QUELLEN.md` | 2759 | `fc5cccc2334dd7ac…` | Manifest-Abgleich | MATCH |
| `SELFTEST.txt` | 871 | `9f1a0fec4679d936…` | Manifest-Abgleich + Vergleich mit Reproduktionslog | konsistent |
| `author.jsonl` (Muster) | 905 | `c04e6077a60fd282…` | Manifest + `identity.py` | MATCH, 1 Eintrag gültig |
| `authors.jsonl` (Register) | 20111 | `88fc1a2bfe4bc4cc…` | Manifest + `identity.py` | MATCH, **19 Einträge gültig** |
| `controls.py` | 1323 | `3a974be8a6b9fca2…` | Manifest + Ausführung | MATCH, reproduziert |
| `identity.py` | 2292 | `e398beaa750eb7e6…` | Manifest + Ausführung | MATCH, 6/6 Mutanten abgewiesen |
| `trial.py` | 6324 | `b86b458988f64c41…` | Manifest + Ausführung | MATCH, reproduziert |
| `lineage.json` | 1219 | `6b74d26b79492d1a…` | Manifest-Abgleich | MATCH |
| `parent/…R51_2….zip` | 15573 | `71674d5638f05ee107feb753c1efae271ca2c8d87168e90f0ca26f9ea39a582a` | eigener Hash gegen Sidecar + Manifest | MATCH; internes Manifest 8/8 MATCH |

## B · Öffentliche Transferkette (über raw.githubusercontent am PR-Head geprüft)

| Objekt | Bytes | SHA-256 | Prüfweg | Ergebnis |
|---|---:|---|---|---|
| PR 510 (nexusomegac27/NEXUS-OMEGA-EVIDENCE) | — | — | GitHub-API: open, draft=true, merged=false | existiert, nicht gemergt |
| PR-Head `347b3124bdd484a1ec1cb663c083d30e6c714b24` | — | — | GitHub-API | stimmt mit Belegen überein |
| `R51-03_MISTRAL_VIBE_SOURCE_CROSSVALIDATION_RETURN_R0.md` | 15517 | `96ec7b005e3106acab3c4ae643af92b62ed126bfd35b7e53de6b2d2bbb47bdaa` | Rohdownload am PR-Head + eigener Hash | **MATCH** (`lineage.json pr0`, PR-Body, Bytecopy in `logs/`) |
| `R51-04_RETURN_MANIFEST_R0.json` | 890 | `8627da523819a7e517450c4c481a239cc242eb2c3c1fee7c8b7424a0de7deaf3` | Rohdownload am PR-Head + eigener Hash | **MATCH** (`lineage.json pr1`) |
| Issue 123 (CUSTODY) | — | — | GitHub-API | existiert, offen; Autor ist OWNER desselben Kontos |

Grenze: Die Dateien wurden über das öffentliche Repo verifiziert, nicht über einen getrennten Kanal vom Produzenten. „MISTRAL/VIBE (GLM 5.3 Flash via Vibe Work)“ ist im Manifest ausdrücklich als Selbstangabe geführt — das wird hier übernommen, nicht attestiert.

## C · Bibliographie (Primärabruf in diesem Lauf)

| Quelle | Behauptung im Auftrag | Prüfweg | Ergebnis |
|---|---|---|---|
| aclanthology.org/2024.findings-emnlp.888 | Zheng et al., Persona-Prompts | Abruf der Titelseite | ✓ „When ‘A Helpful Assistant’ Is Not Really Helpful…“ |
| arxiv.org/abs/2310.13548 | Sharma et al., Sycophancy | Abruf | ✓ „Towards Understanding Sycophancy in Language Models“ |
| arxiv.org/abs/1210.5552 | Quickest Change Detection | Abruf | ✓ „Quickest Change Detection“ |
| arxiv.org/abs/2605.12406 | Semantic Reward Collapse | Abruf | ✓ „Semantic Reward Collapse and the Preservation of Epistemic Integrity in Adaptive AI Systems“ |
| arxiv.org/abs/2605.22781 | DeltaBox | Abruf + Repo-Suche | ✓ Paper existiert; Repo `dongyunpeng-sjtu/deltabox` existiert (öffentlich, Python) |
| arxiv.org/abs/2611.11216 | Replay Fidelity (K9, „sekundär auffindbar“) | Abruf | ✓ „Replay Fidelity in LLM Agent Evaluation…AppWorld“ — jetzt auch primär bestätigt |
| PubMed PMID 42826112 | QCCPD, IEEE TPAMI, 2.10.2026 | E-utilities esummary | ✓ Titel, Journal, Datum, DOI stimmen (Xu H, Zhang B, Guo J, Zhang C) |
| DOI 10.1109/TPAMI.2026.3740105 | K7 bibliographisch geschlossen | Crossref | ✓ registriert, TPAMI 2026 — **K7 bestätigt** |
| RFC 8493 | BagIt als Prüflisten-Referenz | rfc-editor.org | ✓ „The BagIt File Packaging Format (V1.0)“, Oktober 2018 |

## D · Nicht verifizierbar von hier (NOT_VERIFIABLE_HERE)

Aus `lineage.json` notiert, Bytes lagen nicht vor:

| Objekt | Bytes | SHA-256 (notiert) | Status |
|---|---:|---|---|
| `R513_C~1.TXT` (Transkript) | 61709 | `9c02cd0fc1a64a4fc61f0ef4044b158fa7d5caeffe811763102bb5dd694ad389` | NOT_VERIFIABLE_HERE |
| `NEXUS-~1(20261209-185852).MD` | 12951 | `31f767ec0236a5c2e4f8a3b066334c5d88c86e743f7564610e87587499ae1b1a` | NOT_VERIFIABLE_HERE |
| `NEXUS_~2(20261209-181140).ZIP` | 23052566 | `3f31e24f9dbc7320e57bf0be0a22cab4ed9fa671506c6eba4d93eed5c92f0eb8` | NOT_VERIFIABLE_HERE |
| `NEXUS_~1(20261209-181137).ZIP` | 54166 | `d814452e2f134c4082f92a4913d8ccd3a9d231489863826edc461d1e3737af98` | NOT_VERIFIABLE_HERE |
| `R51_2_~1.ZIP` | 23033746 | `d405666e3ae64e03cea8584bf3bbbdec08139ed6aca61a0ea9227a566665adca` | NOT_VERIFIABLE_HERE |
| `workspace.tar(9).gz` | 425134 | `3bb6a59377cc46936318fd04f6514b4d84faf2abb0da408c1ef403301cd17743` | NOT_VERIFIABLE_HERE |

Weiterhin NICHT_VERIFIZIERT (K1–K6 ungeändert): unbelegte CUSUM/BOCPD-Zahlen, ML4Jets-Zuordnung, CCD-Marker, Guardian-Schichten, Baccaro-Zuschreibung, spezielles Dual-Manifest, TNM v2.0-Zuordnung. UNKNOWN ist nicht REFUTED; diese Posten bleiben außerhalb der Entscheidungsbasis.
