"""HA ingress/headless and mobile layout adaptations; fail on upstream mismatch."""
from pathlib import Path
from shutil import copyfile


def replace(path, old, new):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise RuntimeError(f"Upstream changed: expected exactly one {old!r} in {path}")
    p.write_text(text.replace(old, new), encoding="utf-8")


replace("requirements.txt", "nicegui[native]",
        "nicegui")

replace("tickview/config.py", "CONFIG_FILE = PROJECT_ROOT / \"config.yaml\"",
        "CONFIG_FILE = DATA_DIR / \"config.yaml\"")

replace("tickview/ui/main_window.py", "href=\"/static/style.css",
        "href=\"static/style.css")

replace("tickview/ui/main_window.py", "src=\"/static/{name}",
        "src=\"static/{name}")

replace("main.py", "ui.run(title=\"TickView\", port=args.port,",
        "ui.run(title=\"TickView\", host=\"127.0.0.1\", port=args.port,")

replace("tickview/ui/main_window.py", "    with ui.column().classes(\"page-root w-full\") as page_root:\n        with ui.row().classes(\"topbar w-full\"):",
        "    with ui.column().classes(\"page-root w-full\") as page_root:\n        with ui.row().classes(\"topbar w-full\"):\n            ui.button(\"Tools\", icon=\"fullscreen\", color=None).props(\n                \"flat dense no-caps\"\n            ).classes(\"ha-mobile-focus\").tooltip(\"Toggle chart-only view / tools\")")

replace("tickview/ui/main_window.py", "        + \"\".join(f'<script src=\"static/{name}?v={STATIC_VERSION}\"></script>' for name in STATIC_SCRIPTS)",
        "        + \"\".join(f'<script src=\"static/{name}?v={STATIC_VERSION}\"></script>' for name in STATIC_SCRIPTS)\n        + '<style id=\"ha-mobile-css\">' + (STATIC_DIR / \"ha-mobile.css\").read_text(encoding=\"utf-8\") + \"</style>\"\n        + '<script id=\"ha-mobile-controller\">' + (STATIC_DIR / \"ha-mobile.js\").read_text(encoding=\"utf-8\") + \"</script>\"")

# Embed the assets into the HTML head; no extra browser requests are necessary.
copyfile("/opt/ha-mobile.css", "tickview/ui/static/ha-mobile.css")
copyfile("/opt/ha-mobile.js", "tickview/ui/static/ha-mobile.js")
