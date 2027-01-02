"""Offline advisory only. Origins and root receipts must be validated by caller.
No quorum grants authority, no app dependency, no code application or external I/O.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Report:
    witness: str
    claim: str
    origin: str
    roots: tuple[str, ...]
    verdict: str
    verified: bool = False

def triage(reports, claim):
    relevant = [r for r in reports if r.claim == claim]
    # No first-writer wins. Preserve conflicting variants and count them as unresolved.
    conflicting = {r.witness for r in relevant if len({(q.origin,q.roots,q.verdict,q.verified)
                   for q in relevant if q.witness == r.witness}) > 1}
    unknown = [r for r in relevant if not r.verified or not r.origin or not r.roots
               or r.verdict not in ("SUPPORT","CONTRADICT","INCONCLUSIVE") or r.witness in conflicting]
    good = [r for r in relevant if r not in unknown]
    groups = []
    for r in good:
        connected = [g for g in groups if any(q.origin == r.origin or set(q.roots)&set(r.roots) for q in g)]
        groups = [g for g in groups if g not in connected] + [[r]+[q for g in connected for q in g]]
    statuses = [set(q.verdict for q in g) for g in groups]
    contradict = sum("CONTRADICT" in s for s in statuses)
    support = sum(s == {"SUPPORT"} for s in statuses)
    return {"observed_dependency_groups":len(groups), "support_only_groups":support,
            "contradicting_groups":contradict, "unresolved":len(unknown),
            "independence_established":False, "authority":"NONE",
            "next":"RESOLVE_DISSENT" if contradict or conflicting else
                   "RESOLVE_UNKNOWN" if unknown else
                   "REVIEW_EVIDENCE" if support else "NO_SUPPORT"}

def self_test():
    R=Report
    a=R("1","c","a",("root1",),"SUPPORT",True)
    b=R("2","c","b",("root1","root2"),"SUPPORT",True)
    c=R("3","c","c",("root2",),"CONTRADICT",True)
    d=R("4","c","d",("root3",),"SUPPORT",True)
    assert triage([a,b,c,d],"c")["observed_dependency_groups"]==2
    assert triage([a,b,c,d],"c")["support_only_groups"]==1
    assert triage([a,b,c,d],"c")["next"]=="RESOLVE_DISSENT"
    assert triage([d,c,b,a],"c")==triage([a,b,c,d],"c")
    assert triage([a,a],"c")["observed_dependency_groups"]==1
    assert triage([a,R("1","c","a",("root1",),"CONTRADICT",True)],"c")["next"]=="RESOLVE_DISSENT"
    assert triage([R("5","c","x",("r",),"SUPPORT",False)],"c")["next"]=="RESOLVE_UNKNOWN"
    assert triage([a],"other")["next"]=="NO_SUPPORT"
    assert triage([a,d],"c")["independence_established"] is False
    assert triage([a,d],"c")["authority"]=="NONE"
    return 10

if __name__=="__main__":
    print(f"{self_test()}/10 advisory synthetic assertions PASS")
