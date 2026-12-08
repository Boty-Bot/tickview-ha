"""Build-time smoke test for the language overlay; no access to the data directory."""
import asyncio
from tickview.i18n import LANGUAGES, set_language, tr, js_bootstrap, load_language

assert "de" in LANGUAGES
class EmptySettings:
    async def get_setting(self, key, default):
        return default

assert asyncio.run(load_language(EmptySettings())) == "de"
assert tr("Trendová čára") == "Trendlinie"
assert tr("Indikátory") == "Indikatoren"
assert tr("Tools") == "Werkzeuge"
assert "Alarm" in js_bootstrap()
assert 'window.TV_LANG="de"' in js_bootstrap()
set_language("en")
assert tr("Trendová čára") == "Trend line"
set_language("cs")
assert tr("Trendová čára") == "Trendová čára"
print("HA German locale smoke test passed")
