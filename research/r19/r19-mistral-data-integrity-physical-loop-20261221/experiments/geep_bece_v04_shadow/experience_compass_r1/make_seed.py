"""One-time reported historical transcription from CP48; not prospective enrollment."""
import sys
import zipfile
import json
import hashlib
from pathlib import Path
from experience_compass import digest, replay

def seed(zip_path):
    z=zipfile.ZipFile(zip_path)
    receipt=json.loads(z.read("machine-receipt.json"))
    receipt_sha=hashlib.sha256(z.read("machine-receipt.json")).hexdigest()
    # Bind normalized diagnostic receipt projections, not runtime proof.
    cases=[
      ("controlled-stall","controlled-latch","controlled",
       "Can the diagnostic detect a writer wait?", "Latch blocks writer; offload stack is captured",
       "GAIN", "PASS",8280,
       "Injected stall establishes wait-chain observability, not historical causality.",
       "Capture first blocked operation without injected stall at controlled load."),
      ("natural-backlog","high-rate-overload","natural",
       "What does a deliberately overloaded writer execute?", "Observe writer stack at pending trigger",
       "INCONCLUSIVE","PARTIAL",16160,
       "Reservation wait and hasCallbackDisposition/rawQuery were observed under unpaced synthetic injection; not a target-rate failure.",
       "Compare target-rate before/after rotation at matched database size and record actual queue age."),
      ("invalid-oracle","pre-stop-zero-pending","invalid_pre_stop_oracle",
       "Does pre-STOP pending prove a stall?", "Historical assertion expected zero pending before STOP",
       "INVALID_ORACLE","FAIL",None,
       "616 pending at about 200 callbacks/s is consistent with the intentional 3-s reorder hold; idle worker stacks and clean STOP contradict the assertion.",
       "Separate intentional reorder occupancy from true queue backlog; reconcile after STOP."),
      ("reconciliation","paced-stop-reconciliation","corrected_100hz_reconciliation",
       "Does the bounded paced control reconcile after STOP?", "1000 callbacks; all reservations complete; STOP gap and pending zero",
       "GAIN","PASS",18583,
       "Reported bounded control: 1000 SQLite and segment rows, zero final gap/pending, no drain timeout; no final VC61 long qualification.",
       "Use final reconciliation as control; do not infer G600 or G3600 from this diagnostic.")
    ]
    rows=[]
    for eid,strategy,member,q,falsifier,outcome,terminal,elapsed,lesson,nxt in cases:
        p=dict(schema=1,kind="PLAN",episode="cp48-"+eid,unit="cp48-"+eid,
               node="MISTRAL",context="r52-queue-diagnostic-v1",
               candidate="CP48-diagnostic-family-not-exact-binary",strategy=strategy,
               question=q,falsifier=falsifier,oracle="historical CP48 report and diagnostic logs",
               mode="RETROSPECTIVE")
        r=dict(schema=1,kind="REVIEW",episode=p["episode"],plan_sha256=digest(p),
               evidence_sha256=digest(receipt["diagnostics"][member]),
               evidence_ref=f"CP48 machine-receipt.json sha256={receipt_sha} #/diagnostics/{member} (canonical JSON projection)",
               reviewer="AXIOM",review_status="REPORTED",outcome=outcome,terminal=terminal,
               elapsed_ms=elapsed,lesson=lesson,next_probe=nxt)
        # Reported JUnit wall time is not total probe resource cost.
        r["elapsed_ms"]=None
        rows.extend([p,r])
    replay(rows)
    return rows

if __name__=="__main__":
    for r in seed(sys.argv[1]):
        print(json.dumps(r,sort_keys=True,ensure_ascii=True,separators=(",",":")))
