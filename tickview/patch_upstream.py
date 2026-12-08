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
        "    with ui.column().classes(\"page-root w-full\") as page_root:\n        with ui.row().classes(\"topbar w-full\"):\n            ui.button(tr(\"Tools\"), icon=\"fullscreen\", color=None).props(\n                \"flat dense no-caps\"\n            ).classes(\"ha-mobile-focus\").tooltip(tr(\"Toggle chart-only view / tools\"))")

replace("tickview/ui/main_window.py", "        + \"\".join(f'<script src=\"static/{name}?v={STATIC_VERSION}\"></script>' for name in STATIC_SCRIPTS)",
        "        + \"\".join(f'<script src=\"static/{name}?v={STATIC_VERSION}\"></script>' for name in STATIC_SCRIPTS)\n        + '<style id=\"ha-mobile-css\">' + (STATIC_DIR / \"ha-mobile.css\").read_text(encoding=\"utf-8\") + \"</style>\"\n        + '<script id=\"ha-mobile-controller\">' + (STATIC_DIR / \"ha-mobile.js\").read_text(encoding=\"utf-8\") + \"</script>\"")

# Embed the assets into the HTML head; no extra browser requests are necessary.
copyfile("/opt/ha-mobile.css", "tickview/ui/static/ha-mobile.css")
copyfile("/opt/ha-mobile.js", "tickview/ui/static/ha-mobile.js")

# German translation overlay; keep original Czech and English catalogs intact.
replace("tickview/i18n.py", "LANGUAGES = {\"cs\": \"Čeština\", \"en\": \"English\"}",
        "LANGUAGES = {\"cs\": \"Čeština\", \"en\": \"English\", \"de\": \"Deutsch\"}")

replace("tickview/i18n.py", "_language = DEFAULT_LANGUAGE\n",
        "_language = \"de\"\n")

replace("tickview/i18n.py", "cache.get_setting(LANGUAGE_SETTING, DEFAULT_LANGUAGE)",
        "cache.get_setting(LANGUAGE_SETTING, \"de\")")

replace("tickview/i18n.py", "    return catalog().get(text, text)",
        "    english = catalog().get(text, text)\n    if _language == \"de\":\n        from tickview.ha_de import DE\n        return DE.get(english, english)\n    return english")

replace("tickview/i18n.py", "    return catalog().get(f\"{context}|{text}\") or tr(text)",
        "    english = catalog().get(f\"{context}|{text}\")\n    if _language == \"de\" and english:\n        from tickview.ha_de import DE\n        return DE.get(english, english)\n    return english or tr(text)")

replace("tickview/i18n.py", "    words = js.EN if language != DEFAULT_LANGUAGE else {}",
        "    words = js.EN if language != DEFAULT_LANGUAGE else {}\n    if language == \"de\":\n        from tickview.ha_de import DE\n        words = {key: DE.get(value, value) for key, value in words.items()}")

replace("tickview/ui/static/lightweight_chart.js", "new Intl.NumberFormat('en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits })",
        "new Intl.NumberFormat(window.TV_LANG === 'de' ? 'de-AT' : 'en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits })")

replace("tickview/ui/static/lightweight_chart.js", "const DATE_LOCALE = window.TV_LANG === 'en' ? 'en-US' : 'cs-CZ';",
        "const DATE_LOCALE = window.TV_LANG === 'de' ? 'de-AT' : window.TV_LANG === 'en' ? 'en-US' : 'cs-CZ';")

replace("tickview/ui/main_window.py", "ui.label(\"Save layout\"",
        "ui.label(tr(\"Save layout\")")

replace("tickview/ui/main_window.py", "ui.label(\"Autosave\"",
        "ui.label(tr(\"Autosave\")")

replace("tickview/ui/main_window.py", "ui.label(\"Save indicator template…\"",
        "ui.label(tr(\"Save indicator template…\")")

replace("tickview/ui/main_window.py", "ui.button(\"Alert\"",
        "ui.button(tr(\"Alert\")")

replace("tickview/ui/main_window.py", "ui.label(\"Chart snapshot\"",
        "ui.label(tr(\"Chart snapshot\")")

replace("tickview/ui/main_window.py", "ui.button(\"Watchlist\"",
        "ui.button(tr(\"Watchlist\")")

replace("tickview/ui/main_window.py", "ui.label(\"Symbol\"",
        "ui.label(tr(\"Symbol\")")

replace("tickview/ui/main_window.py", "ui.label(\"Text alignment\"",
        "ui.label(tr(\"Text alignment\")")

replace("tickview/ui/main_window.py", "ui.label(\"Sync in layout\"",
        "ui.label(tr(\"Sync in layout\")")
copyfile('/opt/ha_de.py', 'tickview/ha_de.py')

# Local Home Assistant notification bridge
replace("tickview/logic/alerts.py", "        \"telegram\": bool(source.get(\"telegram\", DEFAULT_NOTIFY[\"telegram\"])),",
        "        **({\"ha\": True} if source.get(\"ha\") is True else {}),\n        \"telegram\": bool(source.get(\"telegram\", DEFAULT_NOTIFY[\"telegram\"])),")

replace("tickview/services/alerts.py", "        return delivery\n",
        "        if notify.get(\"ha\") is True:\n            from tickview.services.ha_notify import send\n            delivery.extend(await send(self._cache, event, test=telegram_prefix.startswith(\"🧪\")))\n        return delivery\n")

replace("tickview/ui/main_window.py", "            alert_notify_telegram.value = bool(notify.get(\"telegram\"))",
        "            alert_notify_ha.value = notify.get(\"ha\") is True\n            alert_notify_telegram.value = bool(notify.get(\"telegram\"))")

replace("tickview/ui/main_window.py", "                \"telegram\": alert_notify_telegram.value,",
        "                \"ha\": bool(alert_notify_ha.value),\n                \"telegram\": alert_notify_telegram.value,")

replace("tickview/ui/main_window.py", "                alert_notify_telegram = ui.checkbox(\"Telegram\")",
        "                alert_notify_ha = ui.checkbox(tr(\"HA push notifications\"))\n                alert_notify_telegram = ui.checkbox(\"Telegram\")")

replace("tickview/ui/main_window.py", "    ibkr_data_dialog = build_ibkr_data_dialog()",
        "    ibkr_data_dialog = build_ibkr_data_dialog()\n    from tickview.ui.ha_notify_dialog import build_ha_dialog\n    open_ha_dialog = build_ha_dialog(cache)")

replace("tickview/ui/main_window.py", "        settings_header(settings_dialog, \"Settings\")",
        "        settings_header(settings_dialog, tr(\"Settings\"))\n        ui.button(tr(\"HA push notifications\"), icon=\"notifications\", on_click=open_ha_dialog).props(\"outline no-caps\")")

replace("tickview/ui/main_window.py", "ui.notify(tr(\"Test alertu: Telegram ani webhook nejsou zapnuté.\"), type=\"info\")",
        "ui.notify(tr(\"No external notification channel enabled.\"), type=\"info\")")
copyfile('/opt/ha_notify.py', 'tickview/services/ha_notify.py')
copyfile('/opt/ha_notify_dialog.py', 'tickview/ui/ha_notify_dialog.py')
