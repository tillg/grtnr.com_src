---
date: 2025-01-15
image: dev_tools.png
excerpt: J'utilise différents outils de développement (Java, Python, Docker...) mais certains d'entre eux, je ne les utilise que rarement. Donc j'oublie comment je les ai installés, quel gestionnaire de versions j'ai utilisé, etc. Ceci est donc une note pour mon futur moi afin de m'y référer.
tags: Mac
translation: fr
source_language: en
source_hash: 89ff6267526d073cd71c491f4ea84cd49b2a029e1590e1da5f2c2474b97270ee
translator: gpt-4o-2024-08-06
translate_date: 2026-12-18T07:09:05.667630+00:00
generated_by: simplified-translation-system
---

![Image amusante de l'IA](dev_tools.png)

Je ne suis pas un développeur professionnel, je le fais pour le plaisir. Et j'aime m'amuser, découvrir de nouvelles technologies, développer toutes sortes de petites choses. Parfois, j'ai besoin de Python, parfois de React/Typescript, Java et plus encore. Pour chaque outil de développement ou langage, il existe plusieurs options pour les installer et gérer leurs versions. Comme j'ai tendance à oublier des choses comme "Comment ai-je installé Python sur cette machine ?", ceci est une note pour mon futur moi, me disant comment j'ai installé chaque outil de développement.

Comme la manière dont certains paquets sont installés peut changer au fil du temps, j'ajouterai des dates à mes choix d'installation.

[TOC]

## Xcode

Xcode est l'outil de développement de base sur Mac. Il contient git et d'autres outils et compilateurs de base.

Je l'installe depuis l'Apple App Store.

## Terminal

Mon terminal préféré est [iTerm2](https://iterm2.com), et je l'installe simplement depuis son site web. Voir [ici](/setting-up-my-terminal/) pour savoir comment je le configure.

## Shell zsh

Sur un nouveau Mac, voici ce que je fais :

```shell
# Vérifier quel Shell j'ai
echo "$SHELL"

# Si ce n'est pas zsh, le définir par défaut
chsh -s "$(which zsh)"

```

## VSCode

... ou VSCode-insiders

**Extensions :**

- **markdownlint** par David Anson (`davidanson.vscode-markdownlint`) - La norme de facto pour le linting markdown avec plus de 10M de téléchargements. Souligne les problèmes en ligne et peut corriger automatiquement lors de l'enregistrement.
  `code --install-extension davidanson.vscode-markdownlint`
  Les fichiers de configuration sont recherchés dans l'ordre : `.markdownlint.jsonc`, `.markdownlint.json`, `.markdownlint.yaml`/`.yml`, ou `.markdownlintrc`. (Ajouté en janvier 2026)

- **Prettier** (`esbenp.prettier-vscode`) - Formateur de code.
  `code --install-extension esbenp.prettier-vscode`
  Activer le formatage lors de l'enregistrement dans les paramètres de VS Code :

  ```json
  {
    "[markdown]": {
      "editor.defaultFormatter": "esbenp.prettier-vscode",
      "editor.formatOnSave": true
    }
  }
  ```

  (Ajouté en janvier 2026)

## Docker

**Janvier 2025 :** Je suis passé de [Docker Desktop](https://www.docker.com/products/docker-desktop/) à [Rancher Desktop](https://rancherdesktop.io).

Note d'installation : J'ai téléchargé la version Apple Silicon, ouvert le DMG et l'ai copiée dans mon répertoire Applications. Le seul détail que j'ai dû faire est de cocher la case "Accès Administratif" dans les paramètres.
![texte alternatif](rancher_prefs.png)

_Registry_: J'utilise différents registres lorsque je travaille sur différents projets.

_Question_: Comment configurer docker pour qu'il télécharge des images depuis un registre spécifique ?

## Java

Voici les options que j'ai vues :

- [jenv](https://github.com/jenv/jenv)
- [SDK man](https://sdkman.io)

**Janvier 2025** : J'ai décidé d'utiliser SDK Man car il couvre également Maven.

**Mini-Aide-mémoire**

- `sdk install java 17.0.12-jbr` installe cette version spécifique de Java
- `sdk list java` affiche toutes les versions de Java disponibles (disponibles pour l'installation)
- Pour lister les versions de Java installées :
  - `sdk offline enable`, afin qu'il liste uniquement les versions installées localement
  - `sdk list java`
  - `sdk offline disable`
- `sdk default java 21.0.6-amzn` définit cette version comme par défaut
  Pour définir une version de Java par défaut dans un répertoire, voir la [commande Env](https://sdkman.io/usage/#env-command)

## Maven

J'utilise simplement `brew install maven`. Pour une version plus ancienne `brew install maven30` installe Maven 3.0.

## Gradle

**Janvier 2025** : J'ai décidé d'utiliser SDK Man pour Gradle également.

Raison : `brew install gradle` a installé la version 8.12.1 de Gradle, mais pour le projet actuel, j'avais besoin de la 8.5.

- `sdk install gradle 8.5` : Installe la version spécifique de gradle
- `sdk use gradle 8.5`

## Node et npm

**Janvier 2025** J'ai décidé d'utiliser [nvm](https://github.com/nvm-sh/nvm).

**Mini-Aide-mémoire**

- `nvm use 16`
- `node -v` affiche la version actuellement utilisée
- `nvm install 12` installe node 12 et l'utilise

## Python

- **Été 2024** : J'utilise [pyenv](https://github.com/pyenv/pyenv)
- Pour installer pyenv : `brew install pyenv`

**Mini-Aide-mémoire**

Pour sélectionner une version de Python installée par Pyenv comme version à utiliser, exécutez l'une des commandes suivantes :

```shell
pyenv install 3.12
pyenv shell <version> -- sélectionner uniquement pour la session shell actuelle
pyenv local <version> -- sélectionner automatiquement chaque fois que vous êtes dans le répertoire courant (ou ses sous-répertoires)
pyenv global <version> -- sélectionner globalement pour votre compte utilisateur
```

## uv (Outils CLI Python)

[uv](https://docs.astral.sh/uv/) est un gestionnaire de paquets Python rapide écrit en Rust. Je l'utilise pour une tâche spécifique : installer des outils en ligne de commande Python autonomes dans leurs propres environnements isolés, sans toucher au Python que [pyenv](#python) gère pour mes projets. Ainsi, pyenv reste mon gestionnaire de versions Python par projet, et uv est la manière dont j'installe des applications Python globales.

**Juin 2026** : Installé via Homebrew. uv lui-même est un binaire autonome unique sans runtime Python propre, donc brew est le bon canal :

`brew install uv`

uv ne regroupe pas Python : lorsqu'un outil a besoin d'un interpréteur, uv en réutilise un qu'il trouve ou télécharge automatiquement un Python autonome géré et le met en cache. Cela signifie qu'un outil installé de cette manière continue de fonctionner peu importe ce que je fais ensuite avec pyenv.

**Mini-Aide-mémoire**

- `uv tool install <package>` installe un outil CLI Python dans son propre environnement isolé (les binaires atterrissent dans `~/.local/bin`)
- `uv tool list` liste les outils installés et les commandes qu'ils exposent
- `uv tool upgrade <package>` / `uv tool upgrade --all` les met à jour
- `uv tool uninstall <package>` supprime un outil
- `uv tool install --python 3.12 <package>` fixe l'interpréteur pour cet outil

Par exemple, j'ai installé [graphify](https://pypi.org/project/graphifyy/) (un CLI de graphe de connaissances) avec `uv tool install graphifyy` — notez que le paquet PyPI est `graphifyy` (double y) tandis que la commande est `graphify`.

## Linting Markdown

`brew install markdownlint-cli2`

## Ruby

Pas encore réfléchi. Éviter Ruby en général... 😉