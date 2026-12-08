# Changelog

## 0.3.3

- Embed the exact patched chart JS in the HTML head instead of requesting the potentially stale static chart asset through ingress. The full script is evaluated once; its exported API carries a build marker.
- Build-time assertions verify that the chart export and inline script are present and safe to embed. If missing, the UI diagnostic reports the build marker and whether the script element is present.
- Full patched JavaScript evaluated with mocked browser globals, both exported toggles exercised. Actual HA runtime/browser not tested.
- Sidebar configuration retains the documented MDI chart-line icon; existing panels may need re-registration in HA. No custom PNG support in the standard sidebar. No changes to persistent data.

## 0.3.2

- Use ordinary NiceGUI Python on_click callbacks with awaited chart JavaScript calls. Show success or diagnostic error toasts, including missing API, uninitialized chart and timeout.
- Use mdi:chart-line in the HA sidebar; the HA ingress panel supports MDI icons only, not the custom PNG. If an existing sidebar entry is stale, toggle Show in sidebar off/on and reload HA.
- Verified exact upstream patch anchors and JavaScript syntax; real HA browser test pending.
- No database or data-directory change.

## 0.3.1

- Fix LOG/VRVP buttons by binding NiceGUI component click events directly to an exported chart API instead of relying on DOM click bubbling.
- Immediate pressed-state feedback; browser-local preferences and redraw retained.
- Patched JavaScript syntax, patch anchors and isolated mocked toggle logic tested; real HA browser test pending.
- Same data path and upstream revision; no database migration.

## 0.3.0

- LOG switches all main price charts between normal and logarithmic scales, retaining browser-local preferences. Indicator panes are unchanged.
- VRVP switches on a visible-range volume profile on the right, with 64 price rows, 70% value area and POC. Recalculates on pan, zoom and live candle changes. Candle volume is distributed uniformly over each candle's high-low range, not actual trade-by-price/order-flow data. No volume yields a message.
- Custom TickView logo in the desktop app header, HA add-on icon/logo, and new Material Design sidebar icon (HA sidebar accepts MDI, not custom PNG).
- Same pinned upstream, storage path and database schema; no migration. Browser preferences are local to the device/browser, not synced between devices.
- Anchor checks, JavaScript syntax and sample profile totals validated against the pinned source; real HA build, mobile UI and log chart testing pending.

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
