"""HA ingress/headless and mobile layout adaptations; fail on upstream mismatch."""
from pathlib import Path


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
        "    async def toggle_ha_chart_focus() -> None:\n        await ui.run_javascript(\"document.querySelector('.page-root').classList.toggle('ha-chart-focus')\")\n\n    with ui.column().classes(\"page-root w-full ha-chart-focus\") as page_root:\n        with ui.row().classes(\"topbar w-full\"):\n            ui.button(\"Tools\", icon=\"fullscreen\", on_click=toggle_ha_chart_focus, color=None).props(\n                \"flat dense no-caps\"\n            ).classes(\"ha-mobile-focus\").tooltip(\"Toggle chart-only view / tools\")")

# Included in TickView's original static-content hash for cache busting.
css = Path("tickview/ui/static/style.css")
with css.open("a", encoding="utf-8") as out:
    out.write("\n" + Path("/opt/ha-mobile.css").read_text(encoding="utf-8"))
