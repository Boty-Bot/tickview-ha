"""Minimal HA ingress/headless adaptations; fail if expected upstream changes."""
from pathlib import Path


def replace(path, old, new):
    p = Path(path)
    text = p.read_text(encoding='utf-8')
    if text.count(old) != 1:
        raise RuntimeError(f'Upstream changed: expected exactly one {old!r} in {path}')
    p.write_text(text.replace(old, new), encoding='utf-8')


# Native pywebview is not required in the HA browser.
replace('requirements.txt', 'nicegui[native]', 'nicegui')
# Preserve both database and provider settings in the add-on's persistent /data.
replace('tickview/config.py', 'CONFIG_FILE = PROJECT_ROOT / "config.yaml"',
        'CONFIG_FILE = DATA_DIR / "config.yaml"')
# Relative asset paths work underneath the HA ingress prefix.
replace('tickview/ui/main_window.py', 'href="/static/style.css', 'href="static/style.css')
replace('tickview/ui/main_window.py', 'src="/static/{name}', 'src="static/{name}')
# Only nginx can reach the application backend.
replace('main.py', 'ui.run(title="TickView", port=args.port,',
        'ui.run(title="TickView", host="127.0.0.1", port=args.port,')
