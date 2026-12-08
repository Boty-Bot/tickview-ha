# TickView für Home Assistant

Experimentelles, inoffizielles Home-Assistant-Add-on für TickView (ARM64/AMD64). Upstream: https://github.com/svopex/TickView

## Installation

In Home Assistant unter Einstellungen > Apps (Add-ons) > App-Shop > Repositories die URL https://github.com/Boty-Bot/tickview-ha hinzufügen. TickView installieren, starten und in der Seitenleiste anzeigen.

## Updates

Home Assistant erkennt Änderungen der Versionsnummer in `tickview/config.yaml`. Vor einem Update Sicherung erstellen. Die Daten sollen in `/data/tickview` erhalten bleiben.

## Status

Version 0.1.0 wurde auf einem Raspberry Pi 5 installiert und gestartet. Version 0.1.1 ergänzt eine mobile Darstellung und fixiert den Upstream-Commit 8056c2f193ebdfdf64c2223ac44e1ebc7756013a (TickView 0.9.1). Der neue Build und das Update wurden noch nicht auf HA OS getestet. Keine offizielle TickView- oder Home-Assistant-Veröffentlichung.

## 0.1.2 mobile hotfix

Fix for the compressed chart and non-working Tools toggle reported on Android in 0.1.1. Same upstream revision and data path. Mobile CSS/JS are embedded in the page. Real device testing pending; make an app backup before updating.

## 0.1.3 – Deutsch

Optional German UI with English fallback; German for new profiles. Existing language preference remains. Select DE in the top bar. Chart date/number formatters use de-AT. Not all dialogs or indicators are translated. Same data path and mobile CSS/JS; backup before update. Device test pending.


## 0.2.0 – HA-Push

In TickView Einstellungen (Zahnrad) → HA-Push-Benachrichtigungen → Geräte auswählen → Empfänger speichern → Test senden. Nur gespeicherte Geräte werden angesprochen. Danach im jeweiligen Alarm HA-Push-Benachrichtigungen aktivieren und speichern. Bestehende Alarme sind zunächst deaktiviert **für HA-Push**, nicht für ihre bisherigen Kanäle. Über HA-Push deaktivieren werden alle Empfänger gelöscht. Geräte werden anhand ihrer registrierten notify.mobile_app_* Aktionen angezeigt. Kein zusätzliches Konto, API-Schlüssel oder Automatisierung erforderlich. Die Companion-App muss registriert sein und Benachrichtigungen erlauben.

TickView nutzt die lokale Supervisor-Core-API mit dem automatisch bereitgestellten Token. Die dafür erforderliche Core-API-Berechtigung ist umfassender als die konkret verwendeten Endpunkte; nur vertrauenswürdige Add-ons installieren. Der Token bleibt serverseitig. Der Android-Kanal heißt TickView Trading. Zustellung hängt von Datenquelle, HA und Companion-Push-Infrastruktur ab. HA-API-Erfolg bestätigt die Annahme der Aktion, nicht den Empfang am Handy. Ein Test ist erforderlich.

Preisalarme und Alarme an einzelnen unterstützten Linien (z. B. Trendlinie, horizontale Linie) verwenden den vorhandenen Alarmdienst auch bei geschlossener Oberfläche. Parallelkanäle sind nicht direkt als Alarmziel verfügbar; einzelne Trendlinien als Grenzen verwenden. Auslösung bei Kerzenschluss ist im vorhandenen Alarmdialog möglich. Zusätzliche EMA/SMA-, RSI- und Volumensignale folgen separat; vorhandene Indikator-Signalalarme bleiben nutzbar. Keine automatische Orderausführung. Vor dem Update sichern; der Geräte-Funktionstest steht aus.

## 0.3.0 – Chart-Skalierung und Volumenprofil

Oben in der Chart-Leiste: **LOG** schaltet die Hauptpreisachsen zwischen linear und logarithmisch um; **VRVP** zeigt das Volumen nach Preisniveau am rechten Rand des sichtbaren Bereichs. Einstellungen bleiben lokal im Browser erhalten. Das Profil nutzt 64 Preiszeilen und 70 % Value Area; die POC-Linie markiert die größte Volumenzone. Die Verteilung ist aus OHLCV-Kerzen geschätzt, keine echten Einzeltransaktionen nach Preis. Ohne Volumendaten wird kein Profil gezeichnet. Das Add-on erhält ein Logo und ein MDI-Seitenleistensymbol. Datenpfad und Upstream bleiben gleich. Vor dem Update sichern; HA-Laufzeit noch nicht getestet.

## 0.3.1 – Button-Hotfix

LOG und VRVP sind direkt an die Chart-API angebunden. Mock-Test für beide Umschalter erfolgreich; echter Gerätetest ausstehend. Kein Datenbankwechsel.

## 0.3.2 – Button-Diagnose und Seitenleiste

LOG und VRVP nutzen reguläre NiceGUI-Klickcallbacks mit Rückmeldung (Ein/Aus oder Fehler). In der HA-Seitenleiste wird mdi:chart-line konfiguriert. Bei einem bereits vorhandenen Eintrag Seitenleistenanzeige aus- und wieder einschalten. Keine Datenmigration. Gerätetest ausstehend.

## 0.3.3 – Chart-Datei direkt eingebettet

Der gepatchte Chart-Code wird direkt in der HTML-Seite eingebettet, um alte JS-Dateien aus dem Ingress-/Browser-Cache zu umgehen. Die Fehlerdiagnose zeigt den Chart-Build und ob das Script-Element vorhanden ist. Die HA-Seitenleiste nutzt weiterhin das dokumentierte MDI-Symbol chart-line. Gerätetest offen; keine Datenmigration.
