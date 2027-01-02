# -*- coding: utf-8 -*-
"""falsification.py — Falsifikationskriterium-Validator (Directional Bias).

Regel (v0.2/v0.3): Jede Sonde muss VOR Ausfuehrung ein Falsifikations-
kriterium nennen ("was wuerde den Agenten widerlegen?"). Ohne Kriterium
oder mit nicht-pruefbarem Kriterium -> DROP_NOISE.

Ein Kriterium gilt als pruefbar, wenn es (a) nicht leer ist, (b) eine
minimale Laenge hat und (c) mindestens ein Verifikations-Prädikat traegt
(WENN/BLEIBT/IDENTISCH/WIDERLEGT/UNGLEICH/... ). Das ist bewusst eine
syntaktische Mindestschwelle, kein semantischer Beweis — der Validator
ist ein Gate, kein Richter.

Falsifikationskriterium dieses Moduls:
  Akzeptiert der Validator ein leeres/stichwortartiges Kriterium, ist
  er defekt (test_falsification.py).
"""
from __future__ import annotations

import re

_MIN_LENGTH = 24
_PREDICATES = (
    "WENN", "IF", "BLEIBT", "IDENTISCH", "WIDERLEGT", "UNGLEICH",
    "STABIL", "MISMATCH", "MATCH", "OHNE", "GENAU", "GLEICH", "HASH",
    "REPRODUZIERT", "NICHT", ">= ", "<= ", ">", "<",
)


class FalsificationValidator:
    """Deterministischer Validator fuer Falsifikationskriterien."""

    def validate(self, criterion: str | None) -> bool:
        if criterion is None:
            return False
        text = criterion.strip()
        if len(text) < _MIN_LENGTH:
            return False
        if not re.search(r"[.?!:;]|ODER|UND", text):
            return False
        upper = text.upper()
        return any(predicate.strip() in upper for predicate in _PREDICATES)
