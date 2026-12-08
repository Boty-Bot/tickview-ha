# TickView für Home Assistant – experimentelle Version 0.1.1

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
Version 0.1.0 wurde auf ARM64 installiert und gestartet. Der Build und das Update auf 0.1.1 sowie die geräteübergreifende Synchronisierung sind noch nicht live getestet. Die Upstream-Revision ist jetzt auf 8056c2f193ebdfdf64c2223ac44e1ebc7756013a (TickView 0.9.1) fixiert und erscheint beim Start im Protokoll. Bei unerwarteten Quellcodezeilen stoppt der Build bewusst.

Bei Fehlern: Installationsfehler / Supervisor-Protokoll bzw. Add-on-Protokoll
kopieren. Bei leerem Chart Browser-Konsole und Netzwerkfehler prüfen. Bei
fehlenden Zeichnungen Layout, Symbol und Datenquelle vergleichen, neu laden.


## Mobile Ansicht (0.1.1)

Auf schmalen Bildschirmen startet die Ansicht ohne seitliche Werkzeugleisten. Oben auf Tools tippen, um die Zeichenwerkzeuge und den rechten Bereich wieder einzublenden. Ein erneuter Tipp schafft wieder Platz für den Chart. Die obere Leiste lässt sich horizontal wischen; Symbol, Zeitintervall, Indikatoren, Sprache und Einstellungen bleiben darüber erreichbar. Der rechte Bereich liegt auf Mobilgeräten über dem Chart und lässt sich über sein aktives Symbol schließen. Auf großen Desktop-Bildschirmen bleibt die ursprüngliche Darstellung erhalten. Der Ansichtsmodus ist nur für die aktuelle Seite und verändert keine Datenbankeinstellung.

Vor dem Update TickView sichern. Danach am PC und Handy dieselbe Aktie, Datenquelle und dasselbe Layout öffnen und vorhandene Trendlinien vergleichen. Änderungen an Datenbank oder Datenpfad sind in dieser Version nicht vorgesehen.

## 0.1.2 – Mobile Hotfix

Auf dem Handy soll der Chart automatisch ohne seitliche Leisten erscheinen. Tools blendet die Leisten wieder ein. Die Watchlist kann dann über ihr Symbol rechts geschlossen werden. Der mobile Modus wird im Browser erkannt und verändert keine Datenbankeinstellung. Die Desktopansicht bleibt bei großen Nicht-Touch-Bildschirmen unverändert. Update und Trendlinien auf dem Gerät überprüfen. Deutsche Übersetzung folgt separat.

## 0.1.3 – Deutsch

Oben in der horizontal scrollbaren Menüleiste DE auswählen (neben CS und EN). Bei neuen Profilen ohne Sprachwahl ist DE Standard. Bestehende Sprache bleibt erhalten. Menüs, Zeichenwerkzeuge und häufige Indikator- und Alarmtexte sind auf Deutsch; fehlende Übersetzungen verwenden Englisch. Zahlen und Datumsangaben in den Chart-Formatierern verwenden de-AT, nicht jedoch zwingend alle Achsen und Dialoge. Keine Änderungen an der Datenbank oder an den gespeicherten Zeichnungen. Vor dem Update sichern; der Geräte-Funktionstest steht aus.

## 0.2.0 – HA-Push

In TickView Einstellungen (Zahnrad) → HA-Push-Benachrichtigungen → Geräte auswählen → Empfänger speichern → Test senden. Nur gespeicherte Geräte werden angesprochen. Danach im jeweiligen Alarm HA-Push-Benachrichtigungen aktivieren und speichern. Bestehende Alarme sind zunächst deaktiviert **für HA-Push**, nicht für ihre bisherigen Kanäle. Über HA-Push deaktivieren werden alle Empfänger gelöscht. Geräte werden anhand ihrer registrierten notify.mobile_app_* Aktionen angezeigt. Kein zusätzliches Konto, API-Schlüssel oder Automatisierung erforderlich. Die Companion-App muss registriert sein und Benachrichtigungen erlauben.

TickView nutzt die lokale Supervisor-Core-API mit dem automatisch bereitgestellten Token. Die dafür erforderliche Core-API-Berechtigung ist umfassender als die konkret verwendeten Endpunkte; nur vertrauenswürdige Add-ons installieren. Der Token bleibt serverseitig. Der Android-Kanal heißt TickView Trading. Zustellung hängt von Datenquelle, HA und Companion-Push-Infrastruktur ab. HA-API-Erfolg bestätigt die Annahme der Aktion, nicht den Empfang am Handy. Ein Test ist erforderlich.

Preisalarme und Alarme an einzelnen unterstützten Linien (z. B. Trendlinie, horizontale Linie) verwenden den vorhandenen Alarmdienst auch bei geschlossener Oberfläche. Parallelkanäle sind nicht direkt als Alarmziel verfügbar; einzelne Trendlinien als Grenzen verwenden. Auslösung bei Kerzenschluss ist im vorhandenen Alarmdialog möglich. Zusätzliche EMA/SMA-, RSI- und Volumensignale folgen separat; vorhandene Indikator-Signalalarme bleiben nutzbar. Keine automatische Orderausführung. Vor dem Update sichern; der Geräte-Funktionstest steht aus.
