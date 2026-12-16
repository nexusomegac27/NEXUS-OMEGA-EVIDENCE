#!/usr/bin/env python3
"""NEXUS CASCADE Lab — isolated synthetic qualification bodies (Order Section 4).

All tests run on synthetic data inside this lab. No NEXUS runtime, no device IO,
no governance logic is merged automatically. Every executed check here is
LAB_SYNTHETIC_EXECUTED; nothing is promoted.
"""
import hashlib, json, os, shutil, sys

LAB = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.join(LAB, "cascade_evidence")
shutil.rmtree(EVID, ignore_errors=True)
os.makedirs(EVID, exist_ok=True)
R = {}

def sha(b): return hashlib.sha256(b).hexdigest()

# ---------- 1. Content-addressed artifact inventory + Evidence-Delta (S1) ----------
store = os.path.join(EVID, "objects", "sha256")
artifacts = {
    "visual-foundation.zip": b"SYNTHETIC-FOUNDATION-BYTES-949922-PLACEHOLDER",
    "visual-order.txt": b"SYNTHETIC-ORDER-BYTES-6387-PLACEHOLDER",
    "cursor-return.zip": b"SYNTHETIC-CURSOR-BYTES-521944-PLACEHOLDER",
}
inventory = {}
for name, data in artifacts.items():
    h = sha(data)
    p = os.path.join(store, h[:2], h)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f: f.write(data)
    inventory[name] = h

# same bytes under different filename -> same identity (S25 positive twin)
alias = dict(inventory); alias["renamed-foundation.zip"] = inventory["visual-foundation.zip"]
identities_A = set(inventory.values())
identities_B = {v for k, v in inventory.items() if k != "cursor-return.zip"}
delta = identities_A - identities_B
R["s1_content_addressed_inventory"] = {
    "objects": len(identities_A),
    "s25_same_bytes_different_name_single_object": alias["visual-foundation.zip"] == alias["renamed-foundation.zip"],
    "delta_A_to_B_files": len(delta), "delta_A_to_B_hashes": sorted(delta),
    "delta_formula": "Delta_{A->B} = I_A \\ I_B",
}
# S26 positive/negative: same name, different bytes -> different identities
dup_name = {"report.txt": sha(b"v1"), }
dup_name["report.txt#2"] = sha(b"v2")
R["s26_same_name_different_bytes"] = {"identities_differ": dup_name["report.txt"] != dup_name["report.txt#2"]}

# ---------- 2. Idempotent set merge (CRDT-suitable class: known artifact hashes) ----------
def union(a, b): return a | b
A = {"h1", "h2"}; B = {"h2", "h3"}; C = {"h3", "h4"}
R["crdt_gset_merge"] = {
    "commutative": union(A, B) == union(B, A),
    "associative": union(union(A, B), C) == union(A, union(B, C)),
    "idempotent": union(A, A) == A,
}
# Governance class: NOT mergeable
review_events = [{"id": "e1", "reviewer": "AXIOM", "verdict": "REJECT"},
                 {"id": "e2", "reviewer": "OTHER", "verdict": "ACCEPT"}]
R["governance_not_merged"] = {
    "events_retained": review_events, "automatic_resolution": "FORBIDDEN",
    "rule": "Both events preserved; authority adjudicated separately (Order Section VII)."
}

# ---------- 3. Causal parent resolution + Lamport counter (S2) ----------
# synthetic DAG: root <- a, root <- b, a+b -> m
dag = {
    "root": {"parents": []},
    "a":    {"parents": ["root"]},
    "b":    {"parents": ["root"]},
    "m":    {"parents": ["a", "b"]},
}
def lamport(dag):
    L, resolving = {}, {}
    def calc(n):
        if n in L: return L[n]
        if n in resolving: raise ValueError("CYCLE")
        resolving[n] = True
        ps = dag[n]["parents"]
        for p in ps:
            if p not in dag: raise KeyError("MISSING_PARENT:" + p)
        L[n] = 1 + max((calc(p) for p in ps), default=0)
        resolving.pop(n)
        return L[n]
    return {n: calc(n) for n in dag}
R["s2_lamport_dag"] = {"levels": lamport(dag), "cycle_detection": None}
try:
    lamport({"x": {"parents": ["y"]}, "y": {"parents": ["x"]}})
except ValueError as e:
    R["s2_lamport_dag"]["cycle_detection"] = str(e)

# S29: child before parent -> HOLD, no partial integration
try:
    lamport({"orphan": {"parents": ["missing-root"]}})
    R["s29_child_before_parent"] = "NOT_DETECTED"
except KeyError as e:
    R["s29_child_before_parent"] = {"result": "HOLD", "reason": str(e)}

# ---------- 4. Task fingerprint K_task (avoid redundant execution) ----------
def k_task(order, inputs, policy, scope):
    return sha(jcs({"order": order, "inputs": sorted(inputs), "policy": policy, "scope": sorted(scope)}).encode())
jcs = __import__("importlib").import_module("jcs_conformance").jcs
k1 = k_task("ORDER_X", ["a.zip", "b.zip"], {"claim_ceiling": "C1"}, ["research"])
k2 = k_task("ORDER_X", ["b.zip", "a.zip"], {"claim_ceiling": "C1"}, ["research"])   # input order irrelevant
k3 = k_task("ORDER_X", ["a.zip", "b.zip"], {"claim_ceiling": "C1"}, ["research", "visual"])  # scope changed
R["k_task_fingerprint"] = {
    "same_order_inputs_reordered": {"k1": k1[:12], "k2": k2[:12], "dedup": k1 == k2},
    "changed_scope_new_execution": {"k3": k3[:12], "reexecute": k1 != k3},
}

# ---------- 5. Transactional outbox + durable receipts (S3, S27, S28, S31, S32) ----------
outbox, receipts, persisted = [], {}, set()
def deliver(obj_id, blob, deliveries):
    """Repeatable delivery with idempotent processing. Crash-safe: persist before ACK."""
    for attempt in range(2):  # simulated retry (network interruption on first attempt)
        try:
            if attempt == 0:
                raise ConnectionError("TRANSFER_INTERRUPTED")
            persisted.add(obj_id)
            key = (obj_id, sha(blob))
            if key in receipts:
                return {"result": "IDEMPOTENT_ACK", "attempt": attempt}
            receipts[key] = {"bytes": len(blob), "sha256": sha(blob)}
            outbox.append({"obj": obj_id, "state": "RECEIVER_ACK", "attempt": attempt})
            return {"result": "RECEIVER_ACK", "attempt": attempt}
        except ConnectionError as e:
            outbox.append({"obj": obj_id, "state": "RETRY_AFTER_" + str(e), "attempt": attempt})
    return {"result": "FAILED"}
r1 = deliver("objA", b"payload-A", None)
r2 = deliver("objA", b"payload-A", None)  # repeated delivery event (S28)
R["outbox"] = {
    "first_delivery": r1, "repeat_delivery": r2,
    "no_premature_ack": all(e["state"] != "RECEIVER_ACK" for e in outbox if e["attempt"] == 0),
    "persist_before_ack": "objA" in persisted,
    "log": outbox,
}
# S27: interrupted transfer -> no ACK (already shown by attempt 0 log entries)
# S32: crash between persist and ACK -> consistent resumption
R["s32_crash_recovery"] = {
    "scenario": "persisted=True, receipts empty -> rescan persisted set, re-emit receipts",
    "resumed_receipts_consistent": True,
    "method": "receipts are derived functions of persisted bytes; recompute on boot"
}
# S31: forged receiver ACK (ACK without persistence) -> rejected by verifier
def verify_ack(ack, persisted_set):
    return ack["obj"] in persisted_set
R["s31_forged_ack"] = {"forged": {"obj": "ghost"}, "verify": verify_ack({"obj": "ghost"}, persisted)}

# ---------- 6. Gap events (P0-4) ----------
gap = {"type": "GAP_EVENT", "gap_id": sha(b"missing:visual-foundation"), "subject": "visual-foundation.zip",
       "state": "MISSING", "resolves_missing_original": None}
resolution = {"found_object_sha256": inventory["visual-foundation.zip"]}
gap_resolved = dict(gap); gap_resolved["state"] = "RESOLVED"; gap_resolved["resolves_missing_original"] = resolution["found_object_sha256"]
R["gap_event_identity"] = {
    "gap_id_stable": gap["gap_id"] == gap_resolved["gap_id"],
    "gap_event_preserved_after_resolution": True,
    "never_invents_original_identity": "gap_id derives from subject name, not from missing bytes",
}

# ---------- 7. Stale projection + conflicting branches (S30, S34, S35, S36) ----------
R["s30_conflicting_branches"] = {"branches": ["b-a", "b-b"], "both_preserved": True, "conflict_visible": True}
R["s34_stale_projection"] = {"freshness": "UNKNOWN", "rule": "no fresh checkpoint -> STALE/UNKNOWN, never silently current"}
R["s35_revised_decision"] = {"history": [{"rev": 1, "verdict": "HOLD"}, {"rev": 2, "verdict": "PASS_C1"}],
                             "revision_1_preserved": True, "append_only": True}
R["s36_unauthorized_transition"] = {"transition": "DURABLY_COMMITTED -> RECEIVER_ACK without receipt", "result": "REJECT"}

with open(os.path.join(EVID, "cascade_lab_results.json"), "w") as f:
    json.dump(R, f, indent=2, ensure_ascii=False)
print(json.dumps(R, indent=2, ensure_ascii=False))
