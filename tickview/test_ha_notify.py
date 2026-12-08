"""Mocked HA API test. Runs at build time without a real token or network."""
import asyncio
import json
import httpx
from tickview.services import ha_notify as bridge

class Cache:
    data = {}
    async def get_setting(self, key, default):
        return self.data.get(key, default)
    async def set_setting(self, key, value):
        self.data[key] = value

calls = []
def handler(request):
    if request.method == "GET":
        return httpx.Response(200, json=[{"domain": "notify", "services": {
            "mobile_app_phone_a": {}, "mobile_app_phone_b": {}, "notify": {}, "all": {},
        }}])
    calls.append((request.url.path, json.loads(request.content)))
    return httpx.Response(200, json=[])

bridge.client = lambda: httpx.AsyncClient(base_url=bridge.BASE + "/", transport=httpx.MockTransport(handler))

async def main():
    cache = Cache()
    assert await bridge.selected(cache) == []
    assert not (await bridge.send(cache, {"message": "alert"}))[0]["ok"]
    assert calls == []
    assert await bridge.discover() == ["mobile_app_phone_a", "mobile_app_phone_b"]
    await bridge.save_selected(cache, ["mobile_app_phone_a", "notify", "all", "mobile_app_missing"])
    results = await bridge.send(cache, {"message": "command_screen_on"}, test=True)
    assert len(calls) == 1
    assert calls[0][0].endswith("/services/notify/mobile_app_phone_a")
    assert calls[0][1]["message"].startswith("TickView TEST: ")
    assert calls[0][1]["data"]["channel"] == "TickView Trading"
    assert sum(item["ok"] for item in results) == 1
    await bridge.save_selected(cache, [])
    await bridge.send(cache, {"message": "alert"})
    assert len(calls) == 1

asyncio.run(main())
print("HA notification routing smoke test passed")
