"""S02 frozen A. Pure reference for the narrow public adapter contract."""
def evaluate(lane, d):
    if lane == "GEEP":
        roots=set()
        for r,h in d["refs"]:
            if h!=d["pin"]: return ("HOLD","CONFLICT")
            roots.add(r)
        return ("ACCEPT_SCOPED","ONE_ROOT" if len(roots)==1 else "MULTIPLE_ROOTS") if roots else ("HOLD","NO_ROOT")
    if lane == "ANAGNORISIS":
        t=d["pair_ms"]
        if not d["observed"]:
            if t is not None: return ("HOLD","CONTRADICTION")
            return ("REFUSE","DEADLINE") if d["elapsed_ms"]>=5000 else ("HOLD","PENDING")
        if t is None or t<0 or t>d["elapsed_ms"]:return ("HOLD","CONTRADICTION")
        return ("ACCEPT_SCOPED","PAIR") if t<=5000 else ("REFUSE","DEADLINE")
    if lane == "KAIROS":
        if not d["owned"]: return ("REFUSE","FOREIGN")
        if d["terminal"] is None: return ("HOLD","UNKNOWN")
        return ("ACCEPT_SCOPED","VERIFIED") if d["terminal"] and d["exit"]==0 else ("REFUSE","FAILED")
    if lane == "GNOMON":
        if d["total"]<=d["skip"]:return ("HOLD","NO_DENOMINATOR")
        if d["fail"] or d["errors"]:return ("REFUSE","TEST_FAILURE")
        return ("ACCEPT_SCOPED",str(d["total"]-d["skip"]))
    if lane == "BTRF":
        def index(rows):return {k:v for k,v in rows}
        a,b=index(d["old"]),index(d["new"])
        if len(a)!=len(d["old"]) or len(b)!=len(d["new"]):return ("REFUSE","DUPLICATE")
        if a!=b:return ("REFUSE","PAYLOAD")
        if d["epoch"]!=d["bind_epoch"]:return ("REFUSE","STALE")
        return ("ACCEPT_SCOPED","EQUAL")
    if lane == "VIGIL":
        if not d["grant"] or not d["idle"]:return ("REFUSE","AUTHORITY")
        if d["target"]!=d["approved"]:return ("REFUSE","BINDING")
        if not d["ack"]:return ("HOLD","OUTCOME_UNKNOWN")
        return ("ACCEPT_SCOPED","RECEIPT")
    raise ValueError(lane)
