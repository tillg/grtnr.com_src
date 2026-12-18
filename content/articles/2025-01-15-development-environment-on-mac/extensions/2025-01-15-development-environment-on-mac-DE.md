---
date: 2025-01-15
image: dev_tools.png
excerpt: Ich benutze verschiedene Entwickler-Tools (Java, Python, Docker...), aber einige davon nutze ich nur selten. Deshalb vergesse ich, wie ich sie installiert habe, welchen Versionsmanager ich verwendet habe usw. Dies ist also die Notiz an mein zukünftiges Ich, um es nachzuschlagen.
tags: Mac
translation: de
source_language: en
source_hash: 89ff6267526d073cd71c491f4ea84cd49b2a029e1590e1da5f2c2474b97270ee
translator: gpt-4o-2024-08-06
translate_date: 2026-12-18T07:09:07.128749+00:00
generated_by: simplified-translation-system
---

![Lustiges Bild von KI](dev_tools.png)

Ich bin kein professioneller Entwickler, ich mache es aus Spaß. Und ich spiele gerne herum, entdecke neue Technologien und entwickle alle möglichen kleinen Dinge. Manchmal brauche ich Python, manchmal React/Typescript, Java und mehr. Für jedes Entwickler-Tool oder jede Sprache gibt es mehrere Möglichkeiten, wie man sie installiert und ihre Versionen verwaltet. Da ich dazu neige, Dinge zu vergessen wie "Wie habe ich Python auf diesem Rechner installiert?", ist dies eine Notiz an mein zukünftiges Ich, die mir sagt, wie ich jedes Entwickler-Tool installiert habe.

Da sich die Art und Weise, wie bestimmte Pakete installiert werden, im Laufe der Zeit ändern kann, werde ich Daten zu meinen Installationsentscheidungen hinzufügen.

[TOC]

## Xcode

Xcode ist das grundlegende Entwickler-Tooling auf dem Mac. Es enthält Git und andere grundlegende Werkzeuge und Compiler.

Ich installiere es aus dem Apple App Store.

## Terminal

Mein bevorzugtes Terminal ist [iTerm2](https://iterm2.com), und ich installiere es einfach von der Website. Siehe [hier](/setting-up-my-terminal/), wie ich es konfiguriere.

## zsh shell

Auf einem neuen Mac mache ich Folgendes:

```shell
# Überprüfen, welche Shell ich habe
echo "$SHELL"

# Falls es nicht zsh ist, als Standard setzen
chsh -s "$(which zsh)"

```

## VSCode

... oder VSCode-insiders

**Erweiterungen:**

- **markdownlint** von David Anson (`davidanson.vscode-markdownlint`) - Der De-facto-Standard für Markdown-Linting mit über 10 Millionen Downloads. Unterstreicht Probleme inline und kann beim Speichern automatisch beheben.
  `code --install-extension davidanson.vscode-markdownlint`
  Konfigurationsdateien werden in folgender Reihenfolge gesucht: `.markdownlint.jsonc`, `.markdownlint.json`, `.markdownlint.yaml`/`.yml` oder `.markdownlintrc`. (Hinzugefügt im Januar 2026)

- **Prettier** (`esbenp.prettier-vscode`) - Code-Formatter.
  `code --install-extension esbenp.prettier-vscode`
  Formatierung beim Speichern in den VS Code-Einstellungen aktivieren:

  ```json
  {
    "[markdown]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode",
      "editor.formatOnSave": true
    }
  }
  ```

  (Hinzugefügt im Januar 2026)

## Docker

**Januar 2025:** Ich bin von [Docker Desktop](https://www.docker.com/products/docker-desktop/) zu [Rancher Desktop](https://rancherdesktop.io) gewechselt.

Installationshinweis: Die Apple Silicon-Version heruntergeladen, das DMG geöffnet und in mein Anwendungsverzeichnis kopiert. Das einzige Detail, das ich machen musste, war, das Kontrollkästchen "Administrative Access" in den Einstellungen zu aktivieren.
![alt text](rancher_prefs.png)

_Registry_: Ich benutze verschiedene Registries, wenn ich an verschiedenen Projekten arbeite.

_Frage_: Wie konfiguriere ich Docker so, dass es Images aus einem bestimmten Registry zieht?

## Java

Diese Optionen habe ich gesehen:

- [jenv](https://github.com/jenv/jenv)
- [SDK man](https://sdkman.io)

**Januar 2025**: Ich habe mich entschieden, SDK Man zu verwenden, da es auch Maven abdeckt.

**Mini-Cheatsheet**

- `sdk install java 17.0.12-jbr` installiert diese spezielle Java-Version
- `sdk list java` zeigt alle verfügbaren Java-Versionen (zum Installieren) an
- Um die installierten Java-Versionen aufzulisten:
  - `sdk offline enable`, damit werden nur lokal installierte Versionen angezeigt
  - `sdk list java`
  - `sdk offline disable`
- `sdk default java 21.0.6-amzn` setzt diese Version als Standard
  Um eine Java-Version als Standard in einem Verzeichnis festzulegen, siehe den [Env-Befehl](https://sdkman.io/usage/#env-command)

## Maven

Ich benutze einfach `brew install maven`. Für ältere Versionen installiert `brew install maven30` Maven 3.0.

## Gradle

**Januar 2025**: Ich habe mich entschieden, SDK Man auch für Gradle zu verwenden.

Grund: `brew install gradle` installierte Gradle Version 8.12.1, aber für das aktuelle Projekt brauchte ich 8.5.

- `sdk install gradle 8.5`: Installiert die spezifische Gradle-Version
- `sdk use gradle 8.5`

## Node und npm

**Januar 2025** Ich habe mich entschieden, [nvm](https://github.com/nvm-sh/nvm) zu verwenden.

**Mini-Cheatsheet**

- `nvm use 16`
- `node -v` zeigt die aktuell verwendete Version an
- `nvm install 12` installiert Node 12 und verwendet es

## Python

- **Sommer 2024**: Ich benutze [pyenv](https://github.com/pyenv/pyenv)
- Um pyenv zu installieren: `brew install pyenv`

**Mini-Cheatsheet**

Um eine mit Pyenv installierte Python-Version auszuwählen, führe einen der folgenden Befehle aus:

```shell
pyenv install 3.12
pyenv shell <version> -- nur für die aktuelle Shell-Sitzung auswählen
pyenv local <version> -- automatisch auswählen, wann immer du im aktuellen Verzeichnis (oder dessen Unterverzeichnissen) bist
pyenv global <version> -- global für dein Benutzerkonto auswählen
```

## uv (Python CLI-Tools)

[uv](https://docs.astral.sh/uv/) ist ein schneller Python-Paketmanager, der in Rust geschrieben ist. Ich benutze ihn für einen bestimmten Zweck: die Installation von eigenständigen Python-Kommandozeilen-Tools in ihren eigenen isolierten Umgebungen, ohne das Python zu berühren, das [pyenv](#python) für meine Projekte verwaltet. Pyenv bleibt also mein per-Projekt Python-Versionsmanager, und uv ist, wie ich globale Python-Apps installiere.

**Juni 2026**: Über Homebrew installiert. uv selbst ist ein einzelnes, eigenständiges Binary ohne eigene Python-Laufzeit, also ist Brew der richtige Kanal:

`brew install uv`

uv bündelt kein Python: Wenn ein Tool einen Interpreter benötigt, verwendet uv entweder einen vorhandenen oder lädt automatisch ein verwaltetes, eigenständiges Python herunter und speichert es im Cache. Das bedeutet, dass ein auf diese Weise installiertes Tool weiterhin funktioniert, egal was ich später mit pyenv mache.

**Mini-Cheatsheet**

- `uv tool install <package>` installiert ein Python-CLI-Tool in seiner eigenen isolierten Umgebung (Binaries landen in `~/.local/bin`)
- `uv tool list` listet installierte Tools und die Befehle, die sie bereitstellen
- `uv tool upgrade <package>` / `uv tool upgrade --all` aktualisiert sie
- `uv tool uninstall <package>` entfernt ein Tool
- `uv tool install --python 3.12 <package>` fixiert den Interpreter für dieses Tool

Zum Beispiel habe ich [graphify](https://pypi.org/project/graphifyy/) (ein Knowledge-Graph-CLI) mit `uv tool install graphifyy` installiert — beachte, dass das PyPI-Paket `graphifyy` (doppeltes y) ist, während der Befehl `graphify` ist.

## Markdown Linting

`brew install markdownlint-cli2`

## Ruby

Noch nicht darüber nachgedacht. Ruby generell vermeiden... 😉