"""Explicit recipient selection; no default recipients and no broadcast action."""
from nicegui import ui
from tickview.i18n import tr
from tickview.services.ha_notify import discover, selected, save_selected, send


def build_ha_dialog(cache):
    boxes = {}
    busy = False

    async def refresh():
        nonlocal busy
        if busy:
            return
        busy = True
        save_button.disable()
        test_button.disable()
        refresh_button.disable()
        disable_button.disable()
        boxes.clear()
        devices.clear()
        status.set_text(tr("Loading HA devices…"))
        try:
            stored = set(await selected(cache))
            available = await discover()
            with devices:
                for name in available:
                    boxes[name] = ui.checkbox(name.removeprefix("mobile_app_").replace("_", " "), value=name in stored).tooltip(name)
            status.set_text(tr("Select only the devices that should receive trading alerts.") if available else tr("No mobile notification devices found."))
            save_button.enable()
            test_button.enable()
        except Exception:
            status.set_text(tr("HA API unavailable. Check the app permissions and Companion registration."))
        finally:
            busy = False
            refresh_button.enable()
            disable_button.enable()

    async def save():
        if busy:
            return
        names = [name for name, box in boxes.items() if box.value]
        await save_selected(cache, names)
        ui.notify(tr("HA recipients saved."), type="positive")

    async def disable():
        if busy:
            return
        await save_selected(cache, [])
        for box in boxes.values():
            box.value = False
        ui.notify(tr("HA push disabled."), type="positive")

    async def test():
        nonlocal busy
        if busy:
            return
        busy = True
        test_button.disable()
        save_button.disable()
        disable_button.disable()
        refresh_button.disable()
        status.set_text(tr("Sending test to saved recipients…"))
        try:
            results = await send(cache, {"message": tr("Test notification from TickView.")}, test=True)
            status.set_text("; ".join(("✓ " if item["ok"] else "✗ ") + item["channel"] + (": " + item["error"] if item["error"] else "") for item in results))
        finally:
            busy = False
            test_button.enable()
            save_button.enable()
            disable_button.enable()
            refresh_button.enable()

    with ui.dialog() as dialog, ui.card().classes("w-full").style("max-width: 520px; max-height: 85vh; overflow-y: auto"):
        ui.label(tr("HA push notifications")).classes("text-h6")
        ui.label(tr("Select recipients, save, then send a test. Enable HA push separately on each alert.")).classes("text-sm")
        status = ui.label("").classes("text-sm")
        devices = ui.column().classes("w-full gap-1")
        with ui.row().classes("w-full"):
            refresh_button = ui.button(tr("Refresh devices"), on_click=refresh)
            save_button = ui.button(tr("Save recipients"), on_click=save)
            test_button = ui.button(tr("Send test"), on_click=test)
            disable_button = ui.button(tr("Disable HA push"), on_click=disable).props("outline")
            ui.button(tr("Close"), on_click=dialog.close).props("flat")
        save_button.disable()
        test_button.disable()

    async def open_dialog():
        dialog.open()
        await refresh()

    return open_dialog
