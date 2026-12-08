# TickView für Home Assistant – experimentelle Version 0.1.0

Das inoffizielle Add-on installiert das Originalprojekt TickView von
https://github.com/svopex/TickView und passt es für Home Assistant Ingress an.
Es ist kein HACS-Plugin. Keine zusätzlichen Ports, keine Broker-Verbindung.

## Start
1. Installieren, starten, Protokoll prüfen.
2. Weboberfläche öffnen, in Seitenleiste anzeigen aktivieren.
3. Sprache English auswählen, Yahoo Finance als Datenquelle benutzen.
4. BESI.AS und NVDA suchen. Tageskerzen (1D) und EMA 9, SMA 20, SMA 50, RSI 14,
   Volume hinzufügen. Trend Line oder Extended Line auswählen und zeichnen.
5. Layout speichern / Autosave aktivieren. Am Handy dasselbe Layout öffnen oder
   Seite neu laden. Keine gleichzeitige Bearbeitung desselben Layouts empfohlen.

Datenbank und Einstellungen sind für /data/tickview vorgesehen und sollen Neustarts
und normale Add-on-Updates überstehen. Bei Deinstallation können sie gelöscht werden.
Vor Updates ein HA-Backup einschließlich Add-on erstellen.

Yahoo Finance liefert kostenlose, je nach Börse verzögerte Daten. Kein
Realtime-Versprechen. TickView verwaltet keine echten Orders. HA-Push-Alarme
sind nicht Bestandteil dieser ersten Version; TickView hat eigene Webhook-Alarme.

## Teststatus / mögliche Probleme
Der vollständige Docker-Build, die ARM64-Paketinstallation, der tatsächliche
Ingress-Websocket, mobile Bedienung und Synchronisierung konnten nicht live
getestet werden. Beim Installieren wird der aktuelle main-Branch von GitHub
geladen (kein fest gepinntes Release). Die genaue Revision erscheint beim Start
im Protokoll. Wenn sich die erwarteten Quellcodezeilen ändern, stoppt der Build bewusst.

Bei Fehlern: Installationsfehler / Supervisor-Protokoll bzw. Add-on-Protokoll
kopieren. Bei leerem Chart Browser-Konsole und Netzwerkfehler prüfen. Bei
fehlenden Zeichnungen Layout, Symbol und Datenquelle vergleichen, neu laden.
