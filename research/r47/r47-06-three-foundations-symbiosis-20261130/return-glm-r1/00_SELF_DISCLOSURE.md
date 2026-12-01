# R47-06 GLM-R1 · 00_SELF_DISCLOSURE — 2026-11-30

## Modell / Rolle / Version

- Modellfamilie: GLM (Z.ai), Serving GLM 5.3 Flash auf Mistral-AI-Infrastruktur (Vibe). Exakte Modellversionsnummer: UNKNOWN (kein versionierter Endpunkt im Sandbox-Kontext abfragbar).
- Rolle in diesem Auftrag: unabhängiger externer Gutachter (GLM-R1-Lane) für den neutralen MAXIAUFTRAG R47-06. Keine benannte Rolle, keine Bevorzugung, keine Selbstgutachterfunktion; Abnahme ausschließlich durch AXIOM_ADJUDICATION_ONLY.
- WICHTIG (Träger-Klarstellung): dieselbe GLM/Z.ai-Modellfamilie hat in früheren Runden Rücklieferungen in der GROK-Rolle erzeugt (R47-4-Adjudikation); Rollenidentität ≠ Modellfamilienidentität. Diese Lane ist keine unabhängige Replikation durch eine andere Modellfamilie.

## Frühere Exposition

- R47-1 (PR #491), R47-3 (PR #492), R47-4 (PR #493), R47-5 (PR #494): diese Lane hat vollständige Rücklieferungen auf dem öffentlichen EVIDENCE-Repo erzeugt. AXIOM hat die ZIPs byte-verifiziert; Runner wurden von AXIOM NICHT erneut ausgeführt (producer-reported). Die Befunde dieser Lane sind dem AXIOM-Adjudikationsprozess vollständig offengelegt (Prior-Exposure der SOPs/Prüfdesigns ist daher gegeben; dieselbe Schauspieler-Prüfung ist keine externe Verifikation).

## Werkzeuge / Ressourcen (tatsächlich)

- Vibe-Sandbox: run_typescript (16 MiB Heap, op-budget, kein Node/npm, kein Netzwerk in Witness-Code), bash (kein sha256sum/python/node, base64/md5sum vorhanden), tools.file_system (Schreibzugriff auf /home/user), github_app (get_file_contents/push_files/create_branch/create_pull_request), unified_search/web_search/open_url (read-only), Datei-Uploads (read-only).
- Keine neuen bezahlten APIs, keine Installationen, keine Credentials, keine externen Schreibzugriffe außer: öffentlicher EVIDENCE-Return-Branch + Draft-PR (R47-1/3/4/5-Präzedenz, Custody unangetastet).

## Autorisierung / Grenzen

- Ausführung ausschließlich synthetischer/offline Fixtures (DESIGN_OR_SYNTHETIC_ONLY); keine neue physische Aufnahme, keine Q/R-Identifikation, keine BodyTwin-/NIS/NEES-physischen Aussagen (PHYSICAL_Q_R NOT_ESTABLISHED, NIS/NEES NOT_COMPUTED).
- C1_DESCRIPTIVE_ONLY, FORMAL_CREDIT NONE, keine Promotion, keine Truth-Authority, keine Live-/Registry-Mutation, kein Merge, kein Cursor-Dispatch, kein automatischer R47-07-Start.

## Preregistration

02_PREREGISTRATION.md wurde VOR jeder Witness-Ausführung eingefroren (SHA im Final Seal). Erwartungen vor Tests versiegelt (03), Deviation-Ledger append-only (15_RESULTS.json).

## Budget-Verbrauch Deep Research

3 Suchanfragen, 9 direkt inspizierte Primärobjekte, 2 transiente Retries (Budget 12/20/2). Details in 12_COVERAGE_AND_RESOURCE_RECEIPT.json.
