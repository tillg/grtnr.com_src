---
date: 2026-12-22
image: hero.png
excerpt: 167 ans sans solution, maintenant il y a une preuve vérifiée par ordinateur. J'ai construit avec l'IA une explication de l'hypothèse de Riemann, pour tous ceux qui n'ont pas fait d'études en mathématiques.
title: Comprendre l'hypothèse de Riemann
tags: tech, math, ai
translation: fr
source_language: de
source_hash: 7527d634bfbfca03739519d031131fbde4020fe6787d213d70bf95016a955d74
translator: gpt-4o-2024-08-06
translate_date: 2026-12-22T15:24:36.253125+00:00
generated_by: simplified-translation-system
---

En novembre, la nouvelle est tombée : il existe une preuve vérifiée par ordinateur de l'hypothèse de Riemann. 167 ans sans solution, l'un des sept problèmes du millénaire, un prix d'un million de dollars. Et la preuve a été élaborée avec l'IA.

J'ai étudié les mathématiques, mais je n'aurais pas pu (plus) dire de quoi il s'agit dans l'hypothèse de Riemann. Il a donc fallu la comprendre à nouveau.

Un ami m'avait raconté il y a quelque temps que le plus beau dans le fait de faire des mathématiques avec l'IA, c'est qu'on peut poser des questions autant de fois qu'on le souhaite. On peut demander dix fois à l'IA parce qu'on n'a pas compris quelque chose, et elle l'explique patiemment encore et encore. Et même à la onzième fois, on n'a pas honte... 😜

J'ai donc construit une explication : [**L'hypothèse de Riemann, expliquée**](/riemann/).

![La montagne de la fonction zêta, avec Bruno sur la ligne critique](hero.png)
*La montagne de la fonction zêta. Bruno marche sur la ligne autour de laquelle tout tourne.*

## C'était l'objectif

Neuf courts chapitres, pour les curieux sans études en mathématiques. Les connaissances scolaires suffisent.

- Vous commencez avec une somme qui ne s'arrête jamais et qui a pourtant un résultat.
- Les nombres deviennent des flèches, la fonction devient une montagne que vous pouvez faire tourner avec la souris.
- Vous voyez pourquoi il n'y a qu'**une seule** continuation possible pour cette montagne. Et pourquoi là ζ(−1) = −1/12, bien que 1 + 2 + 3 + 4 + … devienne en fait infiniment grand.
- À la fin, vous saurez ce que l'hypothèse dit sur les zéros et ce que cela a à voir avec les nombres premiers.

La page n'explique pas la preuve elle-même. Les gens, honnêtement, ne l'ont pas encore tout à fait comprise.

## Prouvé, mais pas compris

C'est pour moi la partie vraiment passionnante. La preuve est écrite en [Lean](https://lean-lang.org/), un langage dans lequel un ordinateur vérifie chaque étape. Les experts derrière Lean disent : elle est correcte. L'Institut Clay dit : C'est bien, mais nous déciderons de la récompense au plus tôt dans deux ans, et seulement lorsque les gens auront compris la preuve.

Un résultat que l'ordinateur confirme, mais que les humains n'ont pas encore tout à fait saisi. Ce n'est pas nouveau en mathématiques : pour le [théorème des quatre couleurs](https://de.wikipedia.org/wiki/Vier-Farben-Satz) en 1976, c'était similaire. Mais jamais il ne s'agissait d'un problème aussi célèbre. Dans le logiciel, nous connaissons cela depuis plus longtemps : du code qu'une IA a écrit, qui passe tous les tests et que pourtant personne dans l'équipe ne comprend vraiment.

Ce que cela signifie pour un projet :

1. **Vérifié n'est pas compris.** Les tests et les preuves vous disent *que* quelque chose est correct. Vous ne pouvez l'attendre et le développer que lorsque quelqu'un sait *pourquoi*.
2. **Prévoyez la compréhension comme un travail à part entière.** L'Institut Clay prend au moins deux ans. Votre équipe a également besoin de temps pour assimiler les résultats de l'IA, et cela ne figure que rarement dans le plan de projet.
3. **Expliquer est un outil, pas du marketing.** En construisant cette page, j'ai compris plus que lors de la lecture de tous les articles réunis.

## À titre personnel

J'ai construit la page avec Claude, environ 2 heures de travail. Levent Alpöge, de qui provient la preuve, travaille également chez Anthropic. C'est aussi mentionné en bas de la page. J'ai moi-même relu la chronologie. Si vous trouvez malgré tout une erreur : écrivez-moi.

Pour les jours entre les années : une montagne, un ours et une question vieille de 167 ans. Bon voyage ! 😉