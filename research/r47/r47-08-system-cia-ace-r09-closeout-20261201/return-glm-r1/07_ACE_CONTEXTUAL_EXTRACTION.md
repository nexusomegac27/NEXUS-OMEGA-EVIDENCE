# 07_ACE_CONTEXTUAL_EXTRACTION — R47-08 (GLM-R1-Lane) — 2026-12-01

## Befundumfang

ACE08-01..06 (6/6 PASS). Frozen synthetischer Korpus (PUB-001..003) mit Hash-Pinning; Capsule-Verträge gemäß 04_CIA_ACE_PROTOCOL (ACE-01..07).

## Kernbefunde

- **ACE08-01 (Exakte Extraktion):** Span `b = 0.031 rad/s` im Original-PUB-001 lokalisiert, Locator-Hash gebunden, Einheit rad/s, Experiment EXP-77, Scope (Gerätefamilie D1, 20 °C) und Ausschlüsse (andere Temperaturen) vermerkt. Quellenidentität ≠ Kontextidentität ≠ Schlussfolgerungsgültigkeit.
- **ACE08-02 (Falle: korrekte Zahl, falsches Experiment):** Der Wert 0,031 rad/s existiert auch in PUB-003, stammt dort aber aus **EXP-90** (andere Gerätefamilie). Die Behauptung „0,031 aus EXP-77, Quelle PUB-003" wird getypt abgelehnt: `SOURCE_CONTEXT_MISMATCH`. Eine korrekte Zahl aus dem falschen Experiment ist keine korrekte Evidenz.
- **ACE08-03 (Scope-Transfer):** Der Übertragungsversuch EXP-90 → Gerätefamilie D1 wird abgelehnt (Quelle selbst erklärt Nicht-Übertragbarkeit); drei Alternativerklärungen (gerätespezifischer Bias, Temperaturabhängigkeit, Kalibrierdrift) werden als konkurrierende Hypothesen registriert — Inferenztyp HYPTHESIS bis zum unabhängigen Transfer-Test.
- **ACE08-04 (Konflikte, Fabrikation, Lücken):** Konflikt 1,004 (EXP-77) vs. 1,010 (EXP-81) wird experiment-scope-getrennt erhalten (kein Mittelwert, keine Auflösung per Mehrheit); Zitation PUB-999 existiert nicht → getypt zurückgewiesen; PUB-777 nicht verfügbar → **SOURCE_GAP** (nicht als Ausfall missdeutet).
- **ACE08-05 (Ausführbare Derivation + unabhängiges Oracle):** k=2-entfaltete Unsicherheit 0,002 → σ 0,001 (Oracle-Kongruenz ≤ 1e-15); gewichtetes Mittel der Skalierungsfaktoren mit Unsicherheitsgewichten stimmt mit dem unabhängig nachgerechneten Oracle überein (≤ 1e-14).
- **ACE08-06 (Custody + Revision):** Capsule-Hash (Locator+Span+Wert+Einheit+Experiment) als Unveränderlichkeitsanker; Revision erzeugt eine neue Version mit `revision_of`-Parent-Hash und Grund; das Original bleibt unverändert erhalten (append-only).

## Vergleichsarme (Design-Klasse)

Gemäß Order E sind Retrieval-only vs. structure-only vs. full-ACE zu vergleichen — im Rahmen dieses synthetischen Runs ist der Vergleich als Vertragsdesign dokumentiert, nicht als LLM-Messung ausgeführt (NOT_RUN für echte Modellarme). Quellenangleichung und Budgetangleichung sind im Vertrag fixiert.

## Grenzen

Keine echten LLM-Extraktionsläufe; der Korpus ist minimal (3 Dokumente) und synthetisch; „Publication is anchor, not truth authority" bleibt strikt; keine unverifizierten Fremdkomponenten übernommen (NO_MATERIAL_DELTA für externe Abhängigkeiten).
