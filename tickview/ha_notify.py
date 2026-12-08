"""Local HA notification bridge. Never exposes the Supervisor token to the UI."""
import json
import os
import re

import httpx

BASE = "http://supervisor/core/api"
KEY = "ha_push_recipients_v1"
SERVICE = re.compile(r"mobile_app_[a-z0-9_]+\Z")


def valid_names(values):
    if not isinstance(values, list):
        return []
    return sorted({v for v in values if isinstance(v, str) and SERVICE.fullmatch(v)})


async def selected(cache):
    try:
        return valid_names(json.loads(await cache.get_setting(KEY, "[]") or "[]"))
    except (ValueError, TypeError):
        return []


async def save_selected(cache, names):
    await cache.set_setting(KEY, json.dumps(valid_names(names)))


def client():
    token = os.environ.get("SUPERVISOR_TOKEN")
    if not token:
        raise RuntimeError("HA API token unavailable")
    return httpx.AsyncClient(
        base_url=BASE + "/", headers={"Authorization": "Bearer " + token},
        timeout=8.0, follow_redirects=False, trust_env=False,
    )


async def available(http):
    response = await http.get("services")
    response.raise_for_status()
    names = []
    for domain in response.json():
        if domain.get("domain") == "notify":
            names.extend(domain.get("services", {}).keys())
    return valid_names(names)


async def discover():
    async with client() as http:
        return await available(http)


async def send(cache, event, test=False):
    """Send only to explicit saved recipients still registered in local HA."""
    names = await selected(cache)
    if not names:
        return [{"channel": "HA", "ok": False, "error": "No recipients selected"}]
    results = []
    try:
        async with client() as http:
            registered = set(await available(http))
            for name in names:
                channel = "HA: " + name
                if name not in registered:
                    results.append({"channel": channel, "ok": False, "error": "Device unavailable"})
                    continue
                symbol = str(event.get("symbol") or "")
                interval = str(event.get("timeframe") or "")
                prefix = "TickView TEST: " if test else "TickView: "
                # Prefix avoids interpreting a user-defined alert as a Companion command.
                message = prefix + str(event.get("message") or "")[:3000]
                if symbol or interval:
                    message += "\n" + symbol + " · " + interval
                if event.get("price") is not None:
                    message += " · " + str(event["price"])
                try:
                    response = await http.post("services/notify/" + name, json={
                        "title": "TickView" + (" – TEST" if test else ""),
                        "message": message,
                        "data": {"channel": "TickView Trading"},
                    })
                    response.raise_for_status()
                    results.append({"channel": channel, "ok": True, "error": ""})
                except httpx.HTTPStatusError as exc:
                    results.append({"channel": channel, "ok": False, "error": "HTTP " + str(exc.response.status_code)})
                except Exception:
                    results.append({"channel": channel, "ok": False, "error": "Notification request failed"})
    except httpx.HTTPStatusError as exc:
        results.append({"channel": "HA", "ok": False, "error": "HTTP " + str(exc.response.status_code)})
    except Exception:
        results.append({"channel": "HA", "ok": False, "error": "HA API unavailable"})
    return results
