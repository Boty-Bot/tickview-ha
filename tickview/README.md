# TickView HA (inoffiziell)

Lokales Home-Assistant-Add-on für aarch64 (Raspberry Pi 5) und amd64.
Experimentell. Version 0.1.0 lief auf einem Raspberry Pi 5; Version 0.1.1 ist noch nicht auf dem Gerät getestet.

Upstream: https://github.com/svopex/TickView (Apache-2.0).
Das Originalprojekt wird beim Docker-Build heruntergeladen. Dessen Lizenzdatei
bleibt im Image enthalten. Diese Verpackung ist unabhängig vom Originalprojekt.

Siehe DOCS.md für Nutzung und Grenzen.

Version 0.1.2 korrigiert die mobile Darstellung; der Gerätetest steht noch aus.

Version 0.2.0: optionaler HA-Push für bestehende Alarmtypen; Empfänger und jeden Alarm ausdrücklich aktivieren. Siehe Dokumentation.
