---
date: 2026-12-22
title: "Die Riemann-Vermutung verstehen"
excerpt: 167 Jahre offen, jetzt gibt es einen computergeprüften Beweis. Ich habe mir mit KI eine Erklärung der Riemann-Vermutung gebaut, für alle ohne Mathestudium.
Tags: tech, math, ai
image: hero.png
---

Im November kam die Nachricht: Es gibt einen computergeprüften Beweis der Riemann-Vermutung. 167 Jahre offen, eines der sieben Millennium-Probleme, eine Million Dollar Preisgeld. Und entstanden ist der Beweis mit KI.

Ich habe Mathe studiert, hätte aber nicht (mehr) sagen können, worum es bei der Riemann-Vermutung geht. Also musste das wieder neu verstanden werden.

Ein Freund hatte mir vor einiger Zeit mal erzählt, dass das Schönste daran, mit KI Mathematik zu machen, sei, dass man beliebig oft nachfragen kann. Man kann die KI also zehnmal fragen, weil man etwas nicht verstanden hat, und sie erklärt es ganz geduldig wieder und wieder. Und einem selbst ist es auch beim 11. Mal nicht peinlich … 😜

Also habe ich mir eine Erklärung gebaut: [**Die Riemann-Vermutung, erklärt**](/riemann/).

![Das Gebirge der Zeta-Funktion, mit Bruno auf der kritischen Linie](hero.png)
*Das Gebirge der Zeta-Funktion. Bruno läuft auf der Linie, um die sich alles dreht.*

## Das war der Anspruch

Neun kurze Kapitel, für neugierige Menschen ohne Mathematikstudium. Schulwissen reicht.

- Du startest mit einer Summe, die nie aufhört und trotzdem ein Ergebnis hat.
- Aus Zahlen werden Pfeile, aus der Funktion wird ein Gebirge, das du mit der Maus drehen kannst.
- Du siehst, warum es für dieses Gebirge nur **eine** Fortsetzung gibt. Und warum dort ζ(−1) = −1/12 ist, obwohl 1 + 2 + 3 + 4 + … doch eigentlich unendlich groß wird.
- Am Ende weißt du, was die Vermutung über die Nullstellen sagt und was das mit Primzahlen zu tun hat.

Den Beweis selbst erklärt die Seite nicht. Den haben die Menschen, ehrlich gesagt, noch nicht ganz verstanden.

## Bewiesen, aber nicht verstanden

Das ist für mich der eigentlich spannende Teil. Der Beweis ist in [Lean](https://lean-lang.org/) geschrieben, einer Sprache, in der ein Computer jeden Schritt nachprüft. Die Fachleute hinter Lean sagen: Er stimmt. Das Clay-Institut sagt: Schön, aber über das Preisgeld entscheiden wir frühestens in zwei Jahren, und erst, wenn Menschen den Beweis verstanden haben.

Ein Ergebnis, das der Computer bestätigt, das Menschen aber noch nicht ganz nachvollzogen haben. Neu ist das in der Mathematik nicht: Beim [Vierfarbensatz](https://de.wikipedia.org/wiki/Vier-Farben-Satz) 1976 war es ähnlich. Aber noch nie ging es um ein so berühmtes Problem. In der Software kennen wir das schon länger: Code, den eine KI geschrieben hat, der alle Tests besteht und den trotzdem niemand im Team wirklich versteht.

Was das für ein Projekt heißt:

1. **Geprüft ist nicht verstanden.** Tests und Beweise sagen dir, *dass* etwas stimmt. Warten und weiterentwickeln kannst du es erst, wenn jemand weiß, *warum*.
2. **Plane das Verstehen als eigene Arbeit ein.** Das Clay-Institut nimmt sich mindestens zwei Jahre. Dein Team braucht auch Zeit, um KI-Ergebnisse zu durchdringen, und die steht selten im Projektplan.
3. **Erklären ist ein Werkzeug, kein Marketing.** Ich habe beim Bauen dieser Seite mehr verstanden als beim Lesen aller Artikel zusammen.

## In eigener Sache

Die Seite habe ich zusammen mit Claude gebaut, ca. 2 Stunden Aufwand. Levent Alpöge, von dem der Beweis stammt, arbeitet ebenfalls bei Anthropic. Das steht auch unten auf der Seite. Die Zeittafel habe ich selbst gegengelesen. Wenn du trotzdem einen Fehler findest: Schreib mir.

Für die Tage zwischen den Jahren: ein Gebirge, ein Bär und eine Frage, die 167 Jahre alt ist. Viel Spaß beim Wandern. 😉
