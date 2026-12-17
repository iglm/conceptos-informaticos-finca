# Concepts informatiques avec des exemples de ferme

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

Un projet éditorial et technique par **Lucas Mateo Tabares Franco**: explication de l'informatique, de la programmation, des réseaux, des bases de données, des systèmes, de l'architecture et de l'automatisation avec des exemples concrets d'exploitations agricoles — parcelles, café et plantain, pépinières, distances de plantation, récolte, usine humide, intrants, météo, inventaire, itinéraires et districts ruraux (*VÉRÈDES*).

L'analogie de la ferme vous aide à comprendre le mécanisme réel sans sacrifier la précision technique. Pas de données privées, pas d'identification, pas de chemins sensibles.

## Comment ça marche

Chaque épisode vit dans `episodios/NNN-topic/` avec:

1. `guion.md` — l'explication de base: le concept informatique et son analogie agricole.
2. `guion-audio.txt` — une version propre pour la narration et ElevenReader, sans symboles difficiles à lire à haute voix.
3. `audio.mp3` — narré audio, quand il existe. Les nouveaux audios ne sont pas téléchargés sur GitHub: la vidéo ou l'épisode déjà publié est lié à la place.
4. `metadatos.md` — titre, concept, analogie, statut et textes prêts à l'emploi pour YouTube et Spotify.

États: `borrador` (projet) → `listo para audio` (prêt pour l'audio) → `publicado` (publié).

## Canaux

- **YouTube:** video/audio avec un titre, une description, des étiquettes et un résumé du concept.
- **Spotify:** épisode podcast ou capsule audio.
- **ElevenReader:** lecture de la voix naturelle du script propre.

## La règle PUBLICABLE

Lorsque Lucas dit: PUBLICABLE, c'est un publiable.L'explication devient une pièce formelle du projet: un script poli avec un exemple de ferme, un texte propre pour audio/ElevenReader, et des textes et métadonnées pour YouTube et Spotify, stockés dans cette itorie repos avec l'index mis à jour et aucune donnée sensible.

## Index des épisodes

| C'est pas vrai. | Titre | Concept | État |
|---|---|---|---|
| 001 | xarray: données étiquetées, comme des sacs étiquetés | Tableaux multidimensionnels marqués, alignement, fuseaux horaires | publié |

## Vidéos publiées sur YouTube

| Thème | Vidéo |
|---|---|
| Agents légers | https://youtu.be/P5mVeLgltkQ |
| Python, Rust et Go | https://youtu.be/t__FKL9EuqE |
| xarray (épisode 001) | https://youtu.be/xn3Q-1t9P6E |

Seuls les liens vers des vidéos déjà publiées sont enregistrés ici; les audios ne sont pas téléchargés sur GitHub.

## Notes liées (idées récoltées de zk, code MIT propre)

Chaque épisode porte de la matière première avec un unique `id`, `tipo` (type) et `etiquetas` (étiquettes), et peut se lier à d'autres `[[id]]`C'est vrai. Notre propre outil en `herramientas/notas.py` (idées de zk seulement, pas de code GPL): `indice` génère `INDICE.md`, `revisar` détecte les liens rompus, les orphelins et les pièces d'identité dupliquées, `buscar <tag>` filtres par étiquette et `nueva episodio "<title>"` crée un à partir du modèle (`plantillas/episodio.md`). Essais: `python3 -m unittest discover herramientas`.

## Ce qui est inclus

- Episodes numérotés avec un script, texte de narration propre pour audio et textes de publication pour YouTube, Spotify et ElevenReader.
- Notre propre outil de notes liées (`herramientas/notas.py`) avec un index généré, une vérification de lien rompu et une recherche d'étiquettes.
- Un modèle d'épisode ainsi chaque nouvelle pièce naît avec la même structure et le même contrôle de qualité.

## Utilisation

Pour écouter ou lire un épisode, allez dans son dossier sous `episodios/` et ouvrez le script ou l'audio. Pour travailler avec l'index des notes:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## Structure

```text
episodios/NNN-topic/   script, narration, publication and metadata
herramientas/          linked notes (own code, with tests)
plantillas/            new-episode template
```

## État

Projet actif depuis 2026-12-13. Episode 001 (xarray) est déjà publié sur les vidéos YouTube, tout comme les agents légers et les Python, Rust et Go liés ci-dessus; les prochains sont nés lorsque Lucas marque un sujet comme PUBLICABLE. La publication sur YouTube ou Spotify nécessite toujours son mot, pièce par pièce.

## Paternité et licence

Auteur: **Lucas Mateo Tabares Franco**C'est vrai. Cet itory repos utilise deux licences, selon le calque:

- **Outils et code** (`herramientas/`): **MIT** d'une licence.
- **Scénarios et textes d'épisodes**: **Creative Commons Attribution-Part non-commercial-comme 4.0 International (CC BY-NC-SA 4.0)**C'est vrai. Vous pouvez les partager et les adapter en créditant Lucas Mateo Tabares Franco, sans utilisation commerciale et en conservant la même licence sur les versions dérivées: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en

Les détails sont dans [`LICENSE.md`](LICENSE.md)C'est vrai. L'audio n'est pas inclus dans la licence de texte: pour la réutiliser, demandez d'abord à l'auteur.

## Crédit d'origine

Grâce à **zk-org** et les contributeurs [ZK](https://github.com/zk-org/zk), un projet GPL- 3.0 à partir duquel seules des idées de notes liées ont été récoltées. Aucun code GPL n'a été copié; l'implémentation ici est notre propre, sous MIT.

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est libre et open source sous sa licence, et il restera ainsi. Si vous le trouvez utile et que vous souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas nécessaire pour l'utiliser, n'achète pas de fonctionnalités ou de support, et ne modifie pas la licence.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Don de cryptomonnaie</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20; dépôt minimum > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

N'utilisez que le réseau indiqué pour chaque actif; l'envoi sur un autre réseau peut entraîner une perte de fonds.
</details>
