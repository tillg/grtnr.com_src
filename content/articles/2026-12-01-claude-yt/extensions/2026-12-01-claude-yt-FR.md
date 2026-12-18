---
date: 2026-12-01
image: hero.svg
excerpt: Une petite compétence Claude Code qui télécharge et gère des vidéos sur ma chaîne YouTube, par défaut en mode non répertorié - non trouvable, mais visible par toute personne disposant du lien.
title: claude-yt
tags: tech, code, claude
translation: fr
source_language: en
source_hash: 4feb25c7e81671c59d18aa054be80909df37616c47643b9cf1ce1831cd1a95bf
translator: gpt-4o-2024-08-06
translate_date: 2026-12-18T07:09:01.398154+00:00
generated_by: simplified-translation-system
---

Je souhaite souvent partager une vidéo avec quelques personnes : une visite guidée d'un modèle 3D, un enregistrement d'écran d'un outil, un clip familial. La visibilité _non répertoriée_ de YouTube est parfaite pour cela : la vidéo n'apparaît pas dans les recherches ni sur ma chaîne, mais toute personne disposant du lien peut la regarder sans se connecter.

Télécharger via YouTube Studio nécessite cependant beaucoup de clics. Comme je travaille avec [Claude Code](https://www.anthropic.com/claude-code) toute la journée, je voulais simplement pouvoir dire "télécharge ceci en mode non répertorié et donne-moi le lien". J'ai donc créé **claude-yt**.

## Qu'est-ce que c'est

claude-yt est une [compétence Claude Code](https://docs.anthropic.com/en/docs/claude-code/skills) : un court fichier d'instructions plus un petit outil en ligne de commande Python, `yt`, qui communique avec l'[API YouTube Data v3](https://developers.google.com/youtube/v3). Il peut

- **télécharger** une vidéo (visibilité par défaut : non répertoriée),
- **lister** mes téléchargements et **afficher** les détails d'une vidéo,
- **mettre à jour** le titre, la description, les tags ou la visibilité,
- **supprimer** une vidéo - Claude doit d'abord me confirmer.

C'est un outil personnel. Il fonctionne uniquement sur mon Mac, pour ma propre chaîne, et n'est pas offert à d'autres.

## Comment ça fonctionne

- L'outil est un seul script [uv](https://docs.astral.sh/uv/) ; uv installe le client API de Google lors de la première exécution, donc il n'y a rien à configurer manuellement.
- Après une connexion unique à Google, le jeton OAuth est stocké dans le Trousseau de macOS. Il n'est envoyé qu'à Google. Il n'y a ni serveur ni base de données.
- Chaque commande imprime du JSON, ce qui est facile à lire pour Claude et à me renvoyer sous forme de lien.

## Configuration du côté Google

La partie compliquée est Google Cloud, pas le code :

1. Créez un projet Google Cloud et activez l'_API YouTube Data v3_.
2. Configurez l'écran de consentement OAuth comme _Externe_ et ajoutez-vous comme utilisateur test.
3. Créez un client OAuth de type _Application de bureau_ et téléchargez son JSON.
4. Exécutez `yt auth client_secret.json` une fois et connectez-vous.

Deux choses que j'ai apprises en cours de route :

- **Le mode test vous déconnecte chaque semaine.** Tant que l'application est en "Test", le jeton de rafraîchissement de Google expire après 7 jours. Pour publier l'application ("En production"), Google exige une page d'accueil et une politique de confidentialité - ce qui est la principale raison de l'existence de cet article.
- **Les projets non audités sont censés être privés uniquement.** Google indique que les vidéos téléchargées via un projet API non audité sont verrouillées en mode privé. Dans mon test, le téléchargement est resté non répertorié de toute façon ; l'outil vérifie le verrouillage et m'informe si cela se produit.

## Conditions d'utilisation

En utilisant claude-yt, vous acceptez d'être lié par les [Conditions d'utilisation de YouTube](https://www.youtube.com/t/terms). claude-yt est fourni tel quel, sans aucune garantie.

## Confidentialité

claude-yt utilise les services API de YouTube. Ce qu'il accède, où les données sont stockées et comment révoquer l'accès sont décrits dans la [politique de confidentialité de claude-yt](/claude-yt-privacy/).