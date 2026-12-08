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

# 0.3.0: browser-local scale toggle and visible-range volume profile.
replace("tickview/ui/main_window.py", "                ui.icon(\"candlestick_chart\").classes(\"brand-logo\")", "                ui.element(\"span\").classes(\"brand-logo ha-brand-logo\").props('aria-hidden=\"true\"')")
replace("tickview/ui/main_window.py", "                ui.label(\"TickView\")", "                ui.label(\"TickView\")\n            ui.button(\"LOG\", color=None, on_click=ha_toggle_log).props(\"flat dense no-caps\").classes(\"ha-log-scale\").tooltip(\"Logarithmic / linear price scale\")\n            ui.button(\"VRVP\", color=None, on_click=ha_toggle_vrvp).props(\"flat dense no-caps\").classes(\"ha-vrvp\").tooltip(\"Visible range volume profile (estimated from candle volume)\")")
replace("tickview/ui/static/lightweight_chart.js", "  function init(id, options) {", "\n  // HA chart preferences are browser-local and never modify drawing/alert data.\n  function haRead(key) {\n    try { return localStorage.getItem('tickview-ha:' + key) === '1'; } catch (_) { return false; }\n  }\n  function haWrite(key, value) {\n    try { localStorage.setItem('tickview-ha:' + key, value ? '1' : '0'); } catch (_) {}\n  }\n  let haLog = haRead('log');\n  let haVrvp = haRead('vrvp');\n\n  function haSyncButtons() {\n    for (const [selector, value] of [['.ha-log-scale', haLog], ['.ha-vrvp', haVrvp]]) {\n      document.querySelectorAll(selector).forEach(button => {\n        button.setAttribute('aria-pressed', String(value));\n        button.classList.toggle('ha-chart-on', value);\n      });\n    }\n  }\n\n  function haApplyScale(s) {\n    s.chart.priceScale('right').applyOptions({\n      mode: haLog ? LightweightCharts.PriceScaleMode.Logarithmic : LightweightCharts.PriceScaleMode.Normal,\n      autoScale: true,\n    });\n    scheduleOverlayRedraw(s);\n  }\n\n  // Bind to NiceGUI component click; QBtn may stop DOM bubbling.\n  function haToggle(key) {\n    if (key !== 'log' && key !== 'vrvp') throw new Error('Unknown chart toggle');\n    if (!state.size) throw new Error('Chart not ready');\n    if (key === 'log' && (!LightweightCharts.PriceScaleMode || typeof LightweightCharts.PriceScaleMode.Logarithmic !== 'number')) throw new Error('Log scale unavailable in chart library');\n    if (key === 'log') {\n      haLog = !haLog;\n      haWrite('log', haLog);\n      haSyncButtons();\n      for (const s of state.values()) haApplyScale(s);\n    } else {\n      haVrvp = !haVrvp;\n      haWrite('vrvp', haVrvp);\n      haSyncButtons();\n      for (const s of state.values()) scheduleOverlayRedraw(s);\n    }\n    return key === 'log' ? haLog : haVrvp;\n  }\n\n  // Search by candle timestamp, not array index on the combined time scale.\n  function haTimeIndex(candles, time, upper) {\n    let lo = 0, hi = candles.length;\n    while (lo < hi) {\n      const mid = (lo + hi) >>> 1;\n      if (candles[mid].time < time || (upper && candles[mid].time === time)) lo = mid + 1;\n      else hi = mid;\n    }\n    return lo;\n  }\n\n  function haVisibleProfile(s) {\n    const range = s.chart.timeScale().getVisibleRange();\n    if (!range || !Number.isFinite(range.from) || !Number.isFinite(range.to) || !s.candles.length) return null;\n    const first = haTimeIndex(s.candles, range.from, false);\n    const last = haTimeIndex(s.candles, range.to, true) - 1;\n    if (last < first) return null;\n    const key = [first, last, s.haDataVersion || 0].join(':');\n    if (!s.haProfile || s.haProfile.key !== key) {\n      const profile = computeFrvp(s, first, last, { rowsLayout: 'rows', rowSize: 64, valueArea: 70 }, false);\n      s.haProfile = { key, profile };\n    }\n    return s.haProfile.profile;\n  }\n\n  function haDrawVrvp(ctx, s, width, height) {\n    if (!haVrvp || width < 40 || height < 20) return;\n    const profile = haVisibleProfile(s);\n    if (!profile || !profile.levels) {\n      ctx.save();\n      ctx.fillStyle = s.themeName === 'dark' ? '#b2b5be' : '#555b68';\n      ctx.font = '11px sans-serif';\n      ctx.textAlign = 'right';\n      ctx.fillText(window.TV_LANG === 'de' ? 'VRVP: kein Volumen' : 'VRVP: no volume', width - 5, height - 8);\n      ctx.restore();\n      return;\n    }\n    const {up, down, low, rowHeight, count, levels} = profile;\n    let max = 0;\n    for (let i = 0; i < count; i++) max = Math.max(max, up[i] + down[i]);\n    if (!(max > 0)) return;\n    const scale = width * 0.25 / max;\n    ctx.save();\n    for (let i = 0; i < count; i++) {\n      const a = s.candleSeries.priceToCoordinate(low + i * rowHeight);\n      const b = s.candleSeries.priceToCoordinate(low + (i + 1) * rowHeight);\n      if (a === null || b === null || !Number.isFinite(a) || !Number.isFinite(b)) continue;\n      const top = Math.min(a,b), h = Math.max(1, Math.abs(a-b) - 0.5);\n      if (top > height || top + h < 0) continue;\n      const u = up[i] * scale, d = down[i] * scale;\n      const va = i >= levels.vaLow && i <= levels.vaHigh;\n      ctx.fillStyle = va ? 'rgba(38,166,154,0.65)' : 'rgba(38,166,154,0.28)';\n      ctx.fillRect(width-u, top, u, h);\n      ctx.fillStyle = va ? 'rgba(239,83,80,0.65)' : 'rgba(239,83,80,0.28)';\n      ctx.fillRect(width-u-d, top, d, h);\n    }\n    const y = s.candleSeries.priceToCoordinate(levels.poc);\n    if (Number.isFinite(y) && y >= 0 && y <= height) {\n      ctx.strokeStyle = '#d99b28';\n      ctx.lineWidth = 1;\n      ctx.setLineDash([4,3]);\n      ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(width,y); ctx.stroke();\n      ctx.setLineDash([]);\n      ctx.fillStyle = s.themeName === 'dark' ? '#f2c56c' : '#966000';\n      ctx.font = '11px sans-serif';\n      ctx.textAlign = 'right';\n      ctx.fillText('POC', width - 5, Math.max(12,y-4));\n    }\n    ctx.restore();\n  }\n\n  function haInvalidateVolume(s) {\n    s.haDataVersion = (s.haDataVersion || 0) + 1;\n    if (haVrvp) scheduleOverlayRedraw(s);\n  }\n\n  function init(id, options) {")
replace("tickview/ui/static/lightweight_chart.js", "    if (!activeId) activeId = id;\n    createMainSeries(s);", "    if (!activeId) activeId = id;\n    createMainSeries(s);\n    if (haLog) haApplyScale(s);\n    haSyncButtons();")
replace("tickview/ui/static/lightweight_chart.js", "    s.candles = clean;", "    s.candles = clean;\n    haInvalidateVolume(s);")
replace("tickview/ui/static/lightweight_chart.js", "    s.candles = older.concat(s.candles);", "    s.candles = older.concat(s.candles);\n    haInvalidateVolume(s);")
replace("tickview/ui/static/lightweight_chart.js", "    if (!s.hovering) renderLegend(s, candle);", "    if (!s.hovering) renderLegend(s, candle);\n    haInvalidateVolume(s);")
replace("tickview/ui/static/lightweight_chart.js", "    drawIndicatorProfiles(ctx, s, hiddenGroups, pane.width, pane.height);", "    haDrawVrvp(ctx, s, pane.width, pane.height);\n    drawIndicatorProfiles(ctx, s, hiddenGroups, pane.width, pane.height);")

# 0.3.1: explicit NiceGUI component click handler.
replace("tickview/ui/static/lightweight_chart.js", "    init: init,\n    destroy: destroy,", "    init: init,\n    haToggle: haToggle,\n    destroy: destroy,")

# 0.3.2: use standard server-side NiceGUI callbacks and report chart errors.
replace("tickview/ui/main_window.py", "    about_dialog = build_about_dialog()", "    async def ha_toggle_chart(key: str) -> None:\n        try:\n            result = await ui.run_javascript(\n                \"return (() => { const api = window.TickViewChart; \"\n                \"if (!api || typeof api.haToggle !== 'function') \"\n                \"return {error: 'Chart API missing (reload page)'}; \"\n                \"try { return {enabled: api.haToggle(\" + json.dumps(key) + \")}; } \"\n                \"catch (e) { return {error: String(e)}; } })();\",\n                timeout=5.0,\n            )\n            if not isinstance(result, dict) or type(result.get(\"enabled\")) is not bool:\n                detail = result.get(\"error\", \"No chart response\") if isinstance(result, dict) else \"No chart response\"\n                ui.notify(f\"{key.upper()}: {detail}\", type=\"negative\", timeout=8000)\n                return\n            active = result[\"enabled\"]\n            ui.notify(f\"{key.upper()}: \" + ((\"Ein\" if active else \"Aus\") if language == \"de\" else (\"On\" if active else \"Off\")), type=\"positive\", timeout=1500)\n        except Exception as exc:\n            ui.notify(f\"{key.upper()}: {exc}\", type=\"negative\", timeout=8000)\n\n    async def ha_toggle_log() -> None:\n        await ha_toggle_chart(\"log\")\n\n    async def ha_toggle_vrvp() -> None:\n        await ha_toggle_chart(\"vrvp\")\n\n    about_dialog = build_about_dialog()")

# 0.3.3: embed the exact patched chart script to bypass stale ingress assets.
replace("tickview/ui/main_window.py", "\"\".join(f'<script src=\"static/{name}?v={STATIC_VERSION}\"></script>' for name in STATIC_SCRIPTS)", "\"\".join(\n            ('<script id=\"tickview-ha-chart-033\">' + (STATIC_DIR / name).read_text(encoding=\"utf-8\") + '</script>')\n            if name == \"lightweight_chart.js\" else f'<script src=\"static/{name}?v={STATIC_VERSION}\"></script>'\n            for name in STATIC_SCRIPTS\n        )")
replace("tickview/ui/static/lightweight_chart.js", "    haToggle: haToggle,\n    destroy: destroy,", "    haToggle: haToggle,\n    haBuild: '0.3.3',\n    destroy: destroy,")
replace("tickview/ui/main_window.py", "return {error: 'Chart API missing (reload page)'};", "return {error: 'Chart API missing; build=' + (api?.haBuild || 'old') + ', embedded=' + !!document.getElementById('tickview-ha-chart-033')};")
# Refuse to build an image with an unpatched or unsafe-to-embed chart asset.
chart_source = Path("tickview/ui/static/lightweight_chart.js").read_text(encoding="utf-8")
assert chart_source.count("haToggle: haToggle") == 1
assert "haBuild: '0.3.3'" in chart_source
assert "</script" not in chart_source.lower()
