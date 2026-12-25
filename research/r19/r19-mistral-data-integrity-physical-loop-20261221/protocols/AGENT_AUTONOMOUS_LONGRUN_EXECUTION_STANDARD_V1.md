# Ω NEXUS OMEGA — AGENT AUTONOMOUS LONG-RUN EXECUTION STANDARD V1

OBJECT=AGENT_AUTONOMOUS_LONGRUN_EXECUTION_STANDARD_V1
SCOPE=LONG_RUNNING_BUILD_TEST_CAPTURE_ANALYSIS_AND_ARCHIVE_TASKS
AUTHORITY=AXIOM_GOVERNANCE; EXECUTION=ASSIGNED_AGENT_WITH_AVAILABLE_TOOLS
CLAIM=PROCESS_EFFICIENCY_POLICY; NOT_PRODUCT_SCIENTIFIC_VALIDATION

## Purpose
Use supported automated execution and completion mechanisms for long tasks. Keep the assigned agent accountable for knowing what its own active environment can actually do. Avoid spending repeated model turns on passive waiting when the runtime already supports a background process, event trigger, completion callback, or resumable job handle.

## Required cycle
1. Capability self-check before execution: identify in the current session the real process/async tools, job-handle semantics, completion trigger/notification, artifact persistence and current account/session limits. Test only what is needed. State the actual available mechanism in the run card. Do not claim a capability from memory or another account.
2. Select the least-interactive supported mechanism. If a long process can be started once and returns a durable process/job ID, retain that ID. Register/use one supported completion trigger or await the same job. Do not launch repeated polling loops, repeated status checks, duplicate jobs, or additional live-log reads unless a terminal notification is missing and a specific decision depends on a status read.
3. While a task runs, do independent useful work only when it does not perturb the process, device or evidence. Do not issue speculative stop/restart commands. On process completion, inspect the authoritative terminal result once.
4. Adjudicate multiple layers separately: process/job terminal state; test framework result and failed assertions; application/device state; data-store and publication receipts; hashes and archive integrity. A zero exit code, completed trigger or SEALED status alone is not a test PASS.
5. Persist a compact receipt: process/job ID (sanitize where necessary), trigger mechanism, start/terminal times, exact command/test, candidate/source identities, actual terminal test verdict, required artifact hashes, and any non-observed fields as NOT_AVAILABLE. Keep large/private evidence locally; publish only approved sanitized references.
6. On missing capability, trigger loss, process ambiguity, account limit or artifact loss: state the exact limitation once; preserve the current run; do not silently substitute polling, rerun, a new account, a new provider, or a guessed completion state.

## Account and handoff continuity
Every new account/agent intake must read this standard and the newest canonical checkpoint and artifact index. Capability self-check is repeated in that agent's own active environment. Prior agent claims about available tools are evidence, not proof of present capability.

## Efficiency and integrity invariants
- One intended long-run trigger means one job. Do not create a polling/token loop around it.
- A trigger automates waiting; it does not certify the outcome.
- Do not relax scientific thresholds, test oracles, custody, privacy, or failure handling for speed.
- Preserve process, test, source and artifact identities so the result remains reproducible.
- Use a new run only when the current authorization and prior terminal state explicitly permit it.

## R4.5 instance
Mistral used one process ID and one 600-second trigger, without an additional live-polling loop. JUnit then returned a real failure. This is the intended operational pattern; outcome adjudication remains based on JUnit plus readback evidence, not the trigger or ADB return code.
