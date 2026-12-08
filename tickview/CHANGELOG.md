# Changelog

## 0.2.0

- Local Home Assistant mobile notification bridge using the Supervisor Core API.
- Settings dialog discovers mobile_app notify actions; explicit saved recipients, test and disable buttons.
- Per-alert HA push checkbox defaults to off, including existing alerts; no broadcast.
- Existing upstream price, supported individual drawing-line and indicator-signal alerts use the existing background engine. Channel edges and additional EMA/SMA, RSI and volume signals are not implemented in this release.
- Android channel TickView Trading; HA API access enabled (broad Core API permission, used by bridge only for discovery and selected notify actions).
- Mocked routing test included in Docker build; real HA and push delivery tests pending.
- Same database, upstream revision and mobile UI.

## 0.1.3

- Optional German interface (DE), with English fallback for untranslated texts. 385 German lookup entries; not a complete localization.
- German is the default when no language setting is stored. Existing language settings are retained.
- German-Austrian number and date formatting in chart formatters; not every dialog or native price-axis label is localized.
- Same mobile fixes, upstream commit and persistent data path; no migration.
- Language smoke test included in Docker build. Device test pending.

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
