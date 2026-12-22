---
date: 2026-12-28
image: hero.png
excerpt: 167 ans ouverte, maintenant il y a une preuve vérifiée par ordinateur. J'ai créé une explication de l'Hypothèse de Riemann avec l'IA, pour tous ceux sans études de mathématiques.
title: Comprendre l'Hypothèse de Riemann
tags: tech, math, ai
translation: fr
source_language: de
source_hash: 041cbd6c59efe4311163be4c652e855941779d704675bd0933cf57880d4ade1a
translator: gpt-4o-2024-08-06
translate_date: 2026-12-22T15:22:35.273513+00:00
generated_by: simplified-translation-system
---

En novembre, la nouvelle est tombée : il existe une preuve vérifiée par ordinateur de l'Hypothèse de Riemann. 167 ans ouverte, l'un des sept problèmes du millénaire, un prix d'un million de dollars. Et la preuve a été développée avec l'IA.

J'ai étudié les mathématiques, mais je n'aurais pas pu dire (plus) de quoi il s'agissait avec l'Hypothèse de Riemann. Il fallait donc la comprendre à nouveau.

Un ami m'avait raconté il y a quelque temps que le plus beau dans le fait de faire des mathématiques avec l'IA, c'est qu'on peut poser des questions autant de fois qu'on le souhaite. On peut demander dix fois à l'IA parce qu'on n'a pas compris quelque chose, et elle l'explique patiemment encore et encore. Et même à la 11e fois, on n'a pas honte … 😜

J'ai donc créé une explication : [**L'Hypothèse de Riemann, expliquée**](/riemann/).

![La montagne de la fonction Zêta, avec Bruno sur la ligne critique](hero.png)
*La montagne de la fonction Zêta. Bruno marche sur la ligne autour de laquelle tout tourne.*

## C'était l'objectif

Neuf courts chapitres, pour les personnes curieuses sans études de mathématiques. Les connaissances scolaires suffisent.

- Vous commencez avec une somme qui ne s'arrête jamais et qui a pourtant un résultat.
- Les nombres deviennent des flèches, la fonction devient une montagne que vous pouvez faire tourner avec la souris.
- Vous voyez pourquoi il n'y a qu'**une** seule continuation pour cette montagne. Et pourquoi là ζ(−1) = −1/12, bien que 1 + 2 + 3 + 4 + … devienne en fait infiniment grand.
- À la fin, vous savez ce que l'hypothèse dit sur les zéros et ce que cela a à voir avec les nombres premiers.

La preuve elle-même n'est pas expliquée sur le site. Les gens, honnêtement, ne l'ont pas encore tout à fait comprise.

## Prouvé, mais pas compris

C'est pour moi la partie vraiment passionnante. La preuve est écrite en [Lean](https://lean-lang.org/), un langage dans lequel un ordinateur vérifie chaque étape. Les experts derrière Lean disent : Elle est correcte. L'Institut Clay dit : C'est bien, mais nous déciderons de la récompense au plus tôt dans deux ans, et seulement lorsque les gens auront compris la preuve.

Un résultat que l'ordinateur confirme, mais que les humains n'ont pas encore tout à fait compris. Ce n'est pas nouveau en mathématiques : pour le [Théorème des quatre couleurs](https://de.wikipedia.org/wiki/Vier-Farben-Satz) en 1976, c'était similaire. Mais jamais il n'a été question d'un problème aussi célèbre. Dans le logiciel, nous connaissons cela depuis plus longtemps : du code écrit par une IA, qui passe tous les tests et que pourtant personne dans l'équipe ne comprend vraiment.

Ce que cela signifie pour un projet :

1. **Vérifié n'est pas compris.** Les tests et les preuves vous disent *que* quelque chose est correct. Vous ne pouvez l'attendre et le développer que lorsque quelqu'un sait *pourquoi*.
2. **Planifiez la compréhension comme un travail à part entière.** L'Institut Clay prend au moins deux ans. Votre équipe a aussi besoin de temps pour comprendre les résultats de l'IA, et cela n'est rarement prévu dans le plan de projet.
3. **Expliquer est un outil, pas du marketing.** J'ai compris plus en construisant cette page qu'en lisant tous les articles réunis.

## À titre personnel

J'ai construit la page avec Claude, environ 2 heures de travail. Levent Alpöge, de qui provient la preuve, travaille également chez Anthropic. Cela est aussi mentionné en bas de la page. J'ai moi-même relu la chronologie. Si vous trouvez néanmoins une erreur : écrivez-moi.

Pour les jours entre les années : une montagne, un ours et une question vieille de 167 ans. Bon voyage en randonnée. 😉