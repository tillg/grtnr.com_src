---
date: 2016-08-08
image: static_site.jpg
excerpt: Statische Websites werden heutzutage zum Standard. Also habe ich mir das auch angeschaut und einige Website-Generatoren verglichen.
title: Meine statische Website
tags: Tech
translation: de
source_language: en
source_hash: 5a981c82dd48b5fa63ba92e0edbc2f25cf145e4becc5814e2a11c0bcae8728e5
translator: gpt-4o-2024-08-06
translate_date: 2026-12-18T07:09:08.080058+00:00
generated_by: simplified-translation-system
---

Okay, jeder macht es, sogar ich mache es: Statische Websites. Sie sind schnell, sicher und erledigen die Berechnungen dort, wo sie hingehören (solange du keine ausgefallenen Anpassungen brauchst, warum sollte ein Server darüber nachdenken, wie die Seite zur Lesezeit aussieht?). Diese Seite hier ist statisch (erstellt mit [JBake](http://jbake.org/) und gehostet auf [Github](https://github.com/)). Es hat Spaß gemacht, sie einzurichten, sie funktioniert großartig – aber ich könnte meiner Mutter nicht erklären, wie man sie benutzt oder wie man Inhalte darauf veröffentlicht. Und genau darum sollte es bei einem CMS gehen: Es muss in erster Linie benutzbar sein.

Daher brauche ich ein anderes Setup. Ich plane, mir einige verschiedene statische Website-Systeme anzuschauen und eine Liste von Kriterien aufzustellen, anhand derer ich die verschiedenen Generatoren testen möchte...

## Kriterien

- Themes
  - Viele
  - Schön
  - Responsiv

- Einfach zu schreiben
  - Editor mit Vorschau
  - Einfache Handhabung und Referenzierung von Bildern
  - Bilder in der Vorschau
  - Videos
  - Tabellen
  - Code mit Syntax-Highlighting
  - Automatisierte Konsistenzprüfung, d.h. die generierte Website ist korrekt, vollständig, die Verweise zeigen nicht ins Nirwana...

- In der Lage, eine [Accelerated Mobile Page](https://www.ampproject.org/) zu erstellen
- Funktionale Features & Seiten
  - Tags, Tag-Seiten, Tag-Cloud (könnte auch eine Erweiterung sein)
  - Veröffentlichbar auf Github (es ist sehr schnell, kostenlos und zuverlässig)
  - Website privat machen, d.h. nur für registrierte Mitglieder zugänglich
  - Veröffentlichung per E-Mail
  - Kommentare per E-Mail
  - Nachrichten per E-Mail an registrierte Benutzer senden
  - Bilder für schnelle Lieferung skalieren
  - Einfach neue Themes erstellen, Themes sollten nur CSS sein
  - Basierend auf anderem HTML, z.B. Bootstrap-Themes

- Erweiterbare Architektur
  - Kann Dinge hinzufügen, z.B. Bildskalierungsprozess
  - Mindestens eine Programmiersprache, die ich ein wenig kenne – oder die ich neugierig bin zu lernen (das reduziert es im Grunde auf Java und JavaScript)
  - Das generierte HTML sollte so einfach wie möglich sein. Alle Formatierungen befinden sich im CSS

## Generatoren

Beim Durchsuchen der Literatur (und Github) ist dies die Liste der Generatoren, die ich mir wahrscheinlich ansehen sollte:

- Jekyll - Fertig
- Harp JS - Fertig
- Hugo - Fertig
- Metalsmith - Fertig
- Nikola - Fertig
- Octopress - Fertig
- Hexo - Fertig
- Hyde - Fertig
- Pelican - Fertig
- Nanoc - Fertig
- Middleman - Fertig
- Lektor - Fertig
- Gatsby - Fertig
- Expose - Fertig
- Wintersmith - Fertig
- Doc pad - Fertig
- kirby - Fertig

## Evaluationsmatrix

| Generator                                    | Programmiersprache      | Themes    | Formate                                        | Kommentar                                                                                                               |
| :------------------------------------------- | :----------------------- | :-------- | :--------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------- |
| [Jekyll](https://jekyllrb.com/)              | Ruby --                  | Viele ++  | Markdown, Textile, Liquid ++                   |                                                                                                                       |
| _[Harp JS](https://harpjs.com/)_             | NodeJS ++                | Einige 00 | Markdown, EJS, Jade, LESS, Stylus... ++        |                                                                                                                       |
| [Hugo](https://gohugo.io/)                   | GO --                    | Einige 00 | Markdown, asciidoc, reStructure ++             |                                                                                                                       |
| _[Metalsmith](http://www.metalsmith.io/)_    | Node JS --               |           |                                                | Sieht sehr flexibel aus. Siehe auch http://dbushell.com/2015/05/11/wordpress-to-metalsmith/                           |
| [Nikola](https://getnikola.com/)             | Python --                | Wenige -- | reStructuredText, Markdown,                    | Sieht nur so lala aus...                                                                                              |
| [Octopress](http://octopress.org/)           | Python --                | Einige 00 |                                                | Ist nur ein Paket um Jekyll.                                                                                          |
| _[Hexo](https://hexo.io/)_                   | Node JS ++               | Einige 00 | Markdown, verschiedene Geschmacksrichtungen, Jekyll Plugins ++ | Sieht sehr flexibel aus, verwendet Standard-Template-Engines (EJS, Jade, Swig...), erlaubt die Integration von Skripten und Plugins. ++ |
| [Hyde](http://hyde.github.io/)               | Python --                | Wenige -- |                                                |                                                                                                                       |
| [Pelican](http://blog.getpelican.com/)       | Python --                |           |                                                |                                                                                                                       |
| [Nanoc](http://nanoc.ws/)                    | Ruby --                  |           |                                                |                                                                                                                       |
| [Moddleman](https://middlemanapp.com/)       | Python --                |           |                                                |                                                                                                                       |
| [Lektor](https://www.getlektor.com/)         | Python --                |           |                                                |                                                                                                                       |
| [Gatsby](https://github.com/gatsbyjs/gatsby) | Node JS, React           | Keine --  | Markdown 00                                    | Sieht sehr flexibel aus, aber ziemlich komplex...                                                                     |
| [Expose](https://github.com/Jack000/Expose)  | Shell-Skripte --         |           | Markdown und Bilderordner                      | Speziell für Bilderseiten.                                                                                            |
| _[Wintersmith](https://github.com/jnordberg/wintersmith)_      | Node JS, CoffeeScript ++ | Wenige -- | Markdown, Jade, ...                            | Sieht sehr flexibel aus, LESS, Sass, Stylus. Könnte etwas komplex sein...                                             |
| [DocPad](http://docpad.org/)                 | Node JS ++               | Keine --  | Markdown und andere ++                         | Sieht flexibel, aber komplex aus                                                                                      |
| [kirby](https://getkirby.com/)               | PHP --                   |           | Markdown                                       |                                                                                                                       |

Als Ergebnis sollte ich einen genaueren Blick auf _[Harp JS](https://harpjs.com/)_, _[Metalsmith](http://www.metalsmith.io/)_, _[Hexo](https://hexo.io/)_ und _[Wintersmith](https://github.com/jnordberg/wintersmith)_ werfen.

Nach einem schnellen Durchlesen der Websites der oben genannten Tools habe ich mich entschieden, es mit _[Metalsmith](http://www.metalsmith.io/)_ zu versuchen.

## Editoren

Wenn man an die Generierung einer statischen Website aus einer Basis von Markdown-Dateien denkt, wird es schnell natürlich, nach einem guten Editor zu suchen. Was wir von unserem Editor wollen:

- Markdown-Vorschau
- Vorschau inklusive des CSS und anderer Transformationen, die unser Site-Generator verwendet – um sicherzustellen, dass wir das gleiche Ergebnis sehen, wie es in der Produktion angezeigt wird
- Vorschau inklusive Bilder. Das könnte nicht trivial sein, da die Bilder möglicherweise in DEV auf einem anderen Pfad liegen als in PROD...
  Insgesamt bedeutet das, dass der Editor einen Kompilierungs-/Kompositionsprozess starten muss, der die Webansicht jedes Mal erzeugt, wenn die Markdown-Quelle geändert wurde.

Editoren, die wir uns ansehen

| Editor                             | Markdown / HTML Vorschau | Kommentare                    |
| :--------------------------------- | :----------------------- | :---------------------------- |
| Visual Code                        | ?                        | Könnte etwas Passendes haben  |
| Atom                               |                          |                               |
| Brackets                           |                          |                               |
| [Caret.io](https://caret.io/)      |                          |                               |
| [IA Writer](https://ia.net/writer) | Behauptet es...          |                               |

... wahrscheinlich noch einige mehr...

# Geschichte

- August 2016: Diese Seite gestartet
- Jan 2017: Fortgesetzt während des Aufenthalts in Thailand mit der Familie, Tomi & Beate