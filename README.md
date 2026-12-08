# TickView für Home Assistant

Experimentelles, inoffizielles Home-Assistant-Add-on für TickView (ARM64/AMD64). Upstream: https://github.com/svopex/TickView

## Installation

In Home Assistant unter Einstellungen > Apps (Add-ons) > App-Shop > Repositories die URL https://github.com/Boty-Bot/tickview-ha hinzufügen. TickView installieren, starten und in der Seitenleiste anzeigen.

## Updates

Home Assistant erkennt Änderungen der Versionsnummer in `tickview/config.yaml`. Vor einem Update Sicherung erstellen. Die Daten sollen in `/data/tickview` erhalten bleiben.

## Status

Noch kein vollständiger Container-Build oder Test unter HA OS auf ARM64 durchgeführt. Das Dockerfile bezieht derzeit den Upstream-Branch `main`; für reproduzierbare Releases muss ein getesteter Upstream-Stand fixiert werden. Keine offizielle TickView- oder Home-Assistant-Veröffentlichung.
