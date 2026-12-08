# Changelog

## 0.1.2

- Mobile hotfix: include CSS and controller directly in the page head instead of relying on the external stylesheet.
- Detect narrow screens and mobile/touch devices; use document-level view state.
- Tools button toggles the chart-only mode locally, without server round-trip.
- Compact header, overlay watchlist, and chart resizing after toolbar changes.
- Same pinned upstream revision and unchanged persistent database path. No migration.
- Patch anchors checked; real Android/HA runtime test still pending.

## 0.1.1

- Mobile chart-only view by default; Tools button toggles drawing toolbar and side panels.
- Horizontally scrollable mobile top bar and compact overlay watchlist/alerts panel.
- Desktop view unchanged by mobile CSS.
- Pin TickView 0.9.1 upstream revision 8056c2f193ebdfdf64c2223ac44e1ebc7756013a (same reported upstream version as first successful installation; exact original commit not known).
- No database or data-directory changes. Back up before updating; runtime and synchronization tests pending.

## 0.1.0

- Experimentelle Erstversion mit HA Ingress und persistentem Datenverzeichnis.
- ARM64 und AMD64 als Zielarchitekturen konfiguriert; Laufzeit noch nicht verifiziert.
