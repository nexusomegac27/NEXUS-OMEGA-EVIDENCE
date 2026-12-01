# 09 ACTUAL VECTOR RASTER OUTPUTS (R48-03)

## Gelieferte Vektor-Ausgaben (analytisch, ohne Renderer)

Die Szene wird deterministisch als SVG-String erzeugt (`renderScene(fixedScene())`). Bestandteile: Polyline ev-curve mit Provenienz-ID L0:P02b:[100:200], Ellipse cov-ellipse (cx 0.500, cy 0.320, rx 0.180, ry 0.075, rotate 12, Provenienz-ID L0:P02c:[050:150]), Text yaw-unknown mit YAW: UNKNOWN_PHYSICAL, Messstab scale-bar (300 bis 350, y 220), data-gap als gestricheltes Rechteck (Luecke gezeichnet, nicht interpoliert), Einheitenlabel units: m/s^2.

## Mutanten (Fixture-Generator r1, Seeds 48780 bis 48791)

7 Sichtbarkeitsvarianten (text_anchor_end, dx_offscreen, text_length_1, fill_rgba_transparent, stroke_width_0_0001, root_opacity_zero, root_display_none), jeweils 12 Seeds = 84 Mutanten. Positivpartner: plain und attr_reorder (benign, muessen RELEASE erzeugen). Erweiterte Batterie: geometry_nonfinite_transform, malformed_transform, duplicate_group_geometry_id, units_move_offscreen, missing_semantic_layer.

## Echtes Raster: NOT_RUN_RESOURCE

Ein echtes Pixel-Raster (CairoSVG oder Browser) wurde NICHT erzeugt: kein Renderer in dieser Sandbox, keine bezahlten Calls. Die R48-02-Adjudikation hatte gezeigt, dass ein globales 97-%-Schwelle-Raster die Sichtbarkeitsdefekte verpasst (Recall 0.976 bis 1.0 bei X0001 bis X0004). Diese Lane ersetzt das Raster durch das per-element typisierte Sichtbarkeits-Gate plus numerisches Occlusion-Orakel (z-Ordnung: spaeteres opakes Rechteck verdeckt frueheres Element, Erkennung ueber Elementgeometrie, nicht ueber Pixel). Das ist eine analytische Reproduktion, kein Ersatz fuer einen zukuenftigen echten Raster-Audit; entsprechend als GAP in 14 registriert.
