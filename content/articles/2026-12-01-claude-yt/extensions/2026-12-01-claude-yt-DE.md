---
date: 2026-12-01
image: hero.svg
excerpt: Eine kleine Claude Code-Fähigkeit, die Videos auf meinem YouTube-Kanal hochlädt und verwaltet, standardmäßig als nicht gelistet - nicht auffindbar, aber für jeden mit dem Link anschaubar.
title: claude-yt
tags: tech, code, claude
translation: de
source_language: en
source_hash: 4feb25c7e81671c59d18aa054be80909df37616c47643b9cf1ce1831cd1a95bf
translator: gpt-4o-2024-08-06
translate_date: 2026-12-18T07:09:02.004278+00:00
generated_by: simplified-translation-system
---

Ich möchte oft ein Video mit ein paar Leuten teilen: eine Durchsicht eines 3D-Modells, eine Bildschirmaufnahme eines Tools, ein Familienclip. YouTubes _nicht gelistete_ Sichtbarkeit ist dafür perfekt: Das Video taucht nicht in der Suche oder auf meinem Kanal auf, aber jeder mit dem Link kann es ohne Anmeldung ansehen.

Das Hochladen über YouTube Studio erfordert jedoch viele Klicks. Da ich sowieso den ganzen Tag mit [Claude Code](https://www.anthropic.com/claude-code) arbeite, wollte ich einfach sagen können: "Lade das als nicht gelistet hoch und gib mir den Link". Also habe ich **claude-yt** gebaut.

## Was es ist

claude-yt ist eine [Claude Code-Fähigkeit](https://docs.anthropic.com/en/docs/claude-code/skills): eine kurze Anleitungsdatei plus ein kleines Python-Kommandozeilen-Tool, `yt`, das mit der [YouTube Data API v3](https://developers.google.com/youtube/v3) kommuniziert. Es kann

- ein Video **hochladen** (Standard-Sichtbarkeit: nicht gelistet),
- meine Uploads **auflisten** und die Details eines Videos **anzeigen**,
- Titel, Beschreibung, Tags oder Sichtbarkeit **aktualisieren**,
- ein Video **löschen** - Claude muss zuerst bei mir nachfragen.

Es ist ein persönliches Tool. Es läuft nur auf meinem Mac, für meinen eigenen Kanal, und wird niemandem sonst angeboten.

## Wie es funktioniert

- Das Tool ist ein einziges [uv](https://docs.astral.sh/uv/)-Skript; uv installiert den Google API-Client beim ersten Start, sodass nichts manuell eingerichtet werden muss.
- Nach einem einmaligen Google-Login bleibt das OAuth-Token im macOS-Schlüsselbund. Es wird nur an Google gesendet. Es gibt keinen Server und keine Datenbank.
- Jeder Befehl gibt JSON aus, was für Claude leicht zu lesen ist und mir als Link zurückgegeben wird.

## Einrichtung der Google-Seite

Der knifflige Teil ist Google Cloud, nicht der Code:

1. Erstelle ein Google Cloud-Projekt und aktiviere die _YouTube Data API v3_.
2. Konfiguriere den OAuth-Zustimmungsbildschirm als _Extern_ und füge dich selbst als Testbenutzer hinzu.
3. Erstelle einen OAuth-Client vom Typ _Desktop-App_ und lade dessen JSON herunter.
4. Führe `yt auth client_secret.json` einmal aus und melde dich an.

Zwei Dinge, die ich unterwegs gelernt habe:

- **Der Testmodus loggt dich wöchentlich aus.** Während die App im "Test" ist, läuft Googles Refresh-Token nach 7 Tagen ab. Um die App zu veröffentlichen ("In Produktion"), möchte Google eine Homepage und eine Datenschutzerklärung - was der Hauptgrund für diesen Artikel ist.
- **Nicht geprüfte Projekte sollen nur privat sein.** Google sagt, dass Videos, die über ein nicht geprüftes API-Projekt hochgeladen werden, auf privat gesperrt sind. In meinem Test blieb der Upload trotzdem nicht gelistet; das Tool überprüft die Sperre und informiert mich, falls es passiert.

## Nutzungsbedingungen

Durch die Nutzung von claude-yt erklärst du dich mit den [YouTube-Nutzungsbedingungen](https://www.youtube.com/t/terms) einverstanden. claude-yt wird wie besehen bereitgestellt, ohne jegliche Gewährleistung.

## Datenschutz

claude-yt nutzt YouTube API-Dienste. Was es zugreift, wo Daten gespeichert werden und wie der Zugriff widerrufen werden kann, wird in der [claude-yt-Datenschutzerklärung](/claude-yt-privacy/) beschrieben.