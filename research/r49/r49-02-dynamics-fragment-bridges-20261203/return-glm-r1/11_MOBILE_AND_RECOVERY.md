# R49-02 Return: Mobile Paritaet und Recovery (11, Receipts MP01-MP08)

Alle acht Checks: PASS, davon MP04, MP06, MP07, MP08 als TYPED_PASS.

## Ergebnisse

- MP01 (Report-Landkarte): R48 G00-G11-Reportlandkarte quellenexakt aus dem dekodierten R1-Return referenziert (G10, vc19, PHYSICAL_Q_R nachgewiesen). VC19 bleibt Kandidat, kein Geraeteanspruch.
- MP02 (X22 CAS): schwacher Guard liefert EFFECT bei falschem Akteur und stale Generation; der echte CAS-Mock lehnt ab (strongDeny) und erlaubt valide Faelle (validEffect). Verschuerfung gegenueber R1: Revocation fuehrt jetzt zwingend zu FORBID, nicht zu UNKNOWN_RECONCILE. Wurzel des anfaenglichen Fails: der Mock behandelte Revocation wie einen unbekannten Zustand.
- MP03 (X18/X19): identische legitime Proben ueberleben ID-basiertes Dedup; ACK erfordert frisches Readback.
- MP04 (X20, TYPED): Transaktionsemulation haelt Event+Outbox-Atomizitaet an allen drei Unterbrechungspunkten. LOCAL_PERSISTENT_EMULATION; echtes SQLite NOT_RUN_RESOURCE.
- MP05 (X24): Unterbrechung nach drop_v1 und vor verify hinterlaesst Zustand ohne Quelltabelle (OperationalError-Aequivalent); Unterbrechung davor laesst die Quelle intakt.
- MP06 (TYPED): alte Schema-Reader auf v2-Klon nicht abwaertskompatibel garantiert; Outbox-Verknuepfung im Erfolgspfad bitgenau erhalten.
- MP07 (TYPED): Android-Vertrag deklariert (int64 ns, UTC-Mapping, Frames, Kovarianz-Schema); Geraetearbeit NOT_RUN_RESOURCE.
- MP08 (TYPED): BodyTwin trennt observed/estimated/predicted/simulated/unknown; L0 unberuehrt (0 Writes). BODYTWIN_VALIDATED=NO bleibt bestehen.

## Smartphone-Paritaet

SMARTPHONE_PARITY_REQUIRED_V1 ist als Vertrag deklariert, aber in dieser Lane nur auf Emulationsebene erfuellt. Es gibt keinen Geraeteablauf, keine Installation, keinen physischen Nachweis. Die Paritaet-Aussage ist C1_DESCRIPTIVE_ONLY.
