# R49-01 · 08 Smartphone / BodyTwin Applicability and Rollback / Migration Evidence

SMARTPHONE_PARITY_REQUIRED_V1 honored. No new physical capture or install; no
ADB action on any operator device; DRREAM isolated; L0 unchanged.

## Reported baseline (from order, not independently verified — SOURCE_GAP)

VC19 com.nexusomega.maps reported installed (CPH2219, Android 13, 13/13 unit,
install + partial launch/UI; reported APK 23,012,236 B bd72ec30…91). VC19
remains an integration candidate, NOT a validated fundamental release; G10
transport criterion NOT replaced by installed version identity.

## Design-mapped requirements (typed)

- MP01 capability map with reviewed N/A: typed NOT_RUN (no source/APK access).
- MP02 exact Android build/config/schema/algorithm scope: NOT_RUN (SOURCE_GAP).
- MP03 UI option availability vs actual effect separation: NOT_RUN (no UI lane);
  requirement recorded: options displayed must be distinguishable from effects
  actually reachable (NCAG states applied at UI level in future builds).
- MP04 offline/stop/reconnect semantics: requirement: ordinary offline safe
  capture may continue only within an active authorized session; NEVER start
  capture on silence; stop must be visible and effective — typed design
  requirement, NOT_RUN on device.
- MP05 X18 different legitimate IDs with identical samples: RETAINED as
  required oracle; not runnable here.
- MP06 X19 current verified ACK before outbox removal + X20 actual local
  transactions: synthetic-clone evidence exists (RC04 outbox preservation,
  RC05 restoration) — migration_receipt RC04/RC05; NOT a device claim.
- MP07 timestamps int64 ns, boot/session/stream/seq, arrival/UTC separate,
  units/frame, reference/covariance: RETAINED as schema requirements.
- MP08 observed/estimated/simulated separation: enforced in runner outputs
  (lane labels DEV_SYNTHETIC_*), no simulated-as-observed anywhere.

## Rollback / migration (mandatory gap kept open)

AOSP adb.1.md: `-r` replacement is NOT downgrade proof; `-d` downgrade applies
to debuggable packages only; signing compatibility and DB recovery are
unverified here. MIGRATION_ROLLBACK_GOLDEN remains UNEXECUTED on any device.
Synthetic clone lane (disposable, local): RC02 forward migration with exact
counts/ids/hashes preserved = TRUE; RC05 interrupted migration (during copy)
restored non-destructively to consistent v1-equivalent with outbox pending=7
preserved = TRUE; RC03 old-schema read compatible = TRUE; RC06 storage
pressure fails explicitly (typed error, no silent truncation) = TRUE; RC01
APK rollback feasibility = NOT_RUN_PHYSICAL; RC08 no physical claim enforced
by design. Code-rollback vs data-rollback distinction: journal covers both
tables; history-only checkpoint counterexample documented (RC07).
