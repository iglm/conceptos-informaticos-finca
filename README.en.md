# Computing Concepts with Farm Examples

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

An editorial and technical project by **Lucas Mateo Tabares Franco**:
explaining computing, programming, networks, databases, systems,
architecture and automation with concrete farm examples — plots, coffee
and plantain, nurseries, planting distances, harvest, the wet mill,
inputs, weather, inventory, routes and rural districts (*veredas*).

The farm analogy helps you understand the real mechanism without
sacrificing technical accuracy. No private data, no credentials, no
sensitive paths.

## How it works

Each episode lives in `episodios/NNN-topic/` with:

1. `guion.md` — the base explanation: the computing concept and its
   farm analogy.
2. `guion-audio.txt` — a clean version for narration and ElevenReader,
   with no symbols that are hard to read aloud.
3. `audio.mp3` — narrated audio, when it exists. New audios are not
   uploaded to GitHub: the already-published video or episode is
   linked instead.
4. `metadatos.md` — title, concept, analogy, status and ready-to-use
   texts for YouTube and Spotify.

States: `borrador` (draft) → `listo para audio` (ready for audio) →
`publicado` (published).

## Channels

- **YouTube:** video/audio with a title, description, tags and a
  summary of the concept.
- **Spotify:** podcast episode or audio capsule.
- **ElevenReader:** natural-voice reading of the clean script.

## The PUBLICABLE rule

When Lucas says “PUBLICABLE”, “this is a publishable” or “mark this as
publishable”, the explanation becomes a formal piece of the project: a
polished script with a farm example, clean text for audio/ElevenReader,
and texts and metadata for YouTube and Spotify, stored in this
repository with the index updated and no sensitive data.

## Episode index

| No. | Title | Concept | Status |
|---|---|---|---|
| 001 | xarray: labelled data, like tagged sacks | Labelled multidimensional arrays, alignment, time zones | published |

## Published videos on YouTube

| Topic | Video |
|---|---|
| Lightweight agents | https://youtu.be/P5mVeLgltkQ |
| Python, Rust and Go | https://youtu.be/t__FKL9EuqE |
| xarray (episode 001) | https://youtu.be/xn3Q-1t9P6E |

Only the links to already-published videos are recorded here; audios
are not uploaded to GitHub.

## Linked notes (ideas harvested from zk, own MIT code)

Each episode carries frontmatter with a unique `id`, `tipo` (type) and
`etiquetas` (tags), and can link to others with `[[id]]`. Our own tool
in `herramientas/notas.py` (ideas from zk only, no GPL code): `indice`
generates `INDICE.md`, `revisar` detects broken links, orphans and
duplicate IDs, `buscar <tag>` filters by tag and
`nueva episodio "<title>"` creates one from the template
(`plantillas/episodio.md`). Tests:
`python3 -m unittest discover herramientas`.

## What is included

- Numbered episodes with a script, clean narration text for audio and
  publication texts for YouTube, Spotify and ElevenReader.
- Our own linked-notes tool (`herramientas/notas.py`) with a generated
  index, a broken-link audit and tag search.
- An episode template so every new piece is born with the same
  structure and the same quality control.

## Usage

To listen to or read an episode, go into its folder under `episodios/`
and open the script or the audio. To work with the notes index:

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

## Status

Active project since 2026-12-13. Episode 001 (xarray) is already
published on YouTube, as are the lightweight-agents and the
Python, Rust and Go videos linked above; the next ones are born when
Lucas marks a topic as PUBLICABLE. Publishing on YouTube or Spotify
always requires his word, piece by piece.

## Authorship and licence

Author: **Lucas Mateo Tabares Franco**. This repository uses two
licences, depending on the layer:

- **Tools and code** (`herramientas/`): **MIT** licence.
- **Episode scripts and texts**: **Creative Commons
  Attribution-NonCommercial-ShareAlike 4.0 International
  (CC BY-NC-SA 4.0)**. You may share and adapt them crediting
  Lucas Mateo Tabares Franco, without commercial use and keeping the
  same licence on derivative versions:
  https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en

Details are in [`LICENSE.md`](LICENSE.md). The audio is not included
in the text licence: to reuse it, ask the author first.

## Origin credit

Thanks to **zk-org** and the contributors to
[zk](https://github.com/zk-org/zk), a GPL-3.0 project from which only
linked-notes ideas were harvested. No GPL code was copied; the
implementation here is our own, under MIT.

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
