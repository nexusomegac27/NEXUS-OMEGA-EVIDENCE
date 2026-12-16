#!/usr/bin/env python3
"""NEXUS CCVM Lab — RFC 8785 JCS conformance reference (P0-2).

Implements ECMAScript-conformant number serialization (the core defect found in
the ABACUS candidate, which used repr(float)) and the correct UTF-16 code-unit
sort key (ABACUS used a lossy .lstrip(b"\xfe\xff") on the key).
Tested against a documented subset of RFC 8785 Appendix B vectors.
"""
import json, hashlib, math, struct, sys

# ---------- ECMAScript Number::toString equivalent (shortest round-trip) ----------
def es_number(x):
    """Serialize a finite IEEE-754 double exactly as ECMAScript ToString(Number)."""
    if math.isnan(x) or math.isinf(x):
        raise ValueError("non-finite number not allowed in I-JSON/JCS")
    if x == 0:
        return "0" if math.copysign(1, x) > 0 else "0"  # -0 serializes as 0 in JCS
    sign = "-" if x < 0 else ""
    x = abs(x)
    # shortest round-trip digits via repr, then reformat per ECMA-262
    r = repr(x)
    if "e" in r or "E" in r:
        mant, exp = r.split("e")
        exp = int(exp)
        mant = mant.replace(".", "").rstrip("0") or "0"
        # decimal exponent of first digit
        k = len(mant)              # number of significant digits
        n = exp + 1                # position of decimal point relative to first digit
    else:
        mant = r.replace(".", "").lstrip("0")
        intpart, _, frac = r.partition(".")
        if intpart.lstrip("0"):
            n = len(intpart.lstrip("0"))
        else:
            n = -len(frac) + len(frac.lstrip("0")) + (len(frac) - len(frac.lstrip("0")))
            # count leading zeros in frac
            n = -(len(frac) - len(frac.lstrip("0"))) + 0
            # n = position such that value = 0.mant * 10**n
            lead = len(frac) - len(frac.lstrip("0"))
            n = -lead
        k = len(mant.rstrip("0")) if "." in r else len(mant)
        mant = mant.rstrip("0") or "0"
        k = len(mant)
    # ECMA-262 ToString(Number) branches:
    #   k <= n <= 21      -> fixed integer notation
    #   0 < n <= 21       -> decimal point after n digits
    #   -6 < n <= 0       -> "0." + (-n zeros) + digits
    #   else              -> exponential d.dddde±xx
    if k <= n <= 21:
        s = mant + "0" * (n - k)
    elif 0 < n <= 21:
        s = mant[:n] + "." + mant[n:]
    elif -6 < n <= 0:
        s = "0." + "0" * (-n) + mant
    else:
        # exponential: d.dddde±xx
        e = n - 1
        frac = mant[1:]
        s = mant[0] + ("." + frac if frac else "") + "e" + ("+" if e >= 0 else "-") + str(abs(e))
    return sign + s

# RFC 8785 Appendix B (subset, independently reconstructed for this lab)
VECTORS = [
    (0, "0"),
    (-0.0, "0"),
    (1.0, "1"),
    (1e-6, "0.000001"),
    (1e20, "100000000000000000000"),
    (1e21, "1e+21"),
    (1e-7, "1e-7"),
    (333333333.33333329, "333333333.3333333"),
    (9007199254740992, "9007199254740992"),
    (5e-324, "5e-324"),
    (1.7976931348623157e308, "1.7976931348623157e+308"),
    (2.2250738585072014e-308, "2.2250738585072014e-308"),
    (1.5, "1.5"),
    (0.5, "0.5"),
    (-3.141592653589793, "-3.141592653589793"),
]

def check_vectors():
    results = []
    for val, expected in VECTORS:
        got = es_number(val)
        results.append((repr(val), expected, got, got == expected))
    return results

# ---------- JCS canonicalization with UTF-16 code-unit sort key ----------
def utf16_key(s: str) -> bytes:
    return s.encode("utf-16-be")  # big-endian: byte order == code-unit order, no stripping

def jcs(v):
    if v is None: return "null"
    if v is True: return "true"
    if v is False: return "false"
    if isinstance(v, int): return str(v)
    if isinstance(v, float): return es_number(v)
    if isinstance(v, str): return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list): return "[" + ",".join(jcs(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + jcs(v[k]) for k in sorted(v, key=utf16_key)) + "}"
    raise TypeError(type(v))

# UTF-16 sort-order demonstration: non-BMP vs U+E000..U+FFFF edge case
SORT_DEMO = ["\uff61", "\U00010000"]  # halfwidth ideographic full stop U+FF61, U+10000 LINEAR B SYLLABLE B008 A
def sort_demo():
    by_cp = sorted(SORT_DEMO)
    by_u16 = sorted(SORT_DEMO, key=utf16_key)
    return {"input": SORT_DEMO, "sorted_by_code_point": by_cp, "sorted_by_utf16be_key": by_u16,
            "differ": by_cp != by_u16}

# ABACUS defect demonstrations
def abacus_defects():
    out = {}
    out["repr_float_1e_6"] = {"python_repr": repr(1e-6), "expected_jcs": "0.000001", "abacus_defect": repr(1e-6) != "0.000001"}
    out["repr_float_1e20"] = {"python_repr": repr(1e20), "expected_jcs": "100000000000000000000", "abacus_defect": repr(1e20) != "100000000000000000000"}
    out["repr_float_1e_7"] = {"python_repr": repr(1e-7), "expected_jcs": "1e-7", "abacus_defect": repr(1e-7) != "1e-7"}
    key = "a\U0001F600b".encode("utf-16-be")
    out["utf16_lstrip_hazard"] = {
        "key_utf16be_prefix": key[:4].hex(),
        "startswith_feff": key.startswith(b"\xfe\xff"),
        "conclusion": "lstrip(b'\xfe\xff') would remove legitimate key bytes whenever a key begins with U+FEFF or U+FFFE/FFFF-class units"
    }
    return out

if __name__ == "__main__":
    report = {
        "es_number_vectors": [ {"input": i, "expected": e, "got": g, "pass": p} for i, e, g, p in check_vectors() ],
        "vector_summary": {"total": len(VECTORS), "pass": sum(1 for *_x, p in check_vectors() if p)},
        "sort_demo": sort_demo(),
        "abacus_defects": abacus_defects(),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
