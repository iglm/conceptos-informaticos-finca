# Informatikkonzepte mit Beispielen vom Hof

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

Ein redaktionelles und technisches Projekt von **Lucas Mateo Tabares Franco**: Erläuterung von Datenverarbeitung, Programmierung, Netzwerken, Datenbanken, Systemen, Architektur und Automatisierung anhand konkreter Beispiele für landwirtschaftliche Betriebe — Parzellen, Kaffee und Kochbananen, Baumschulen, Pflanzstrecken, Ernte, Nassmühle, Inputs, Wetter, Inventar, Routen und Landkreise;*Veredas CAS-Nr.*).

Die Farm-Analogie hilft Ihnen, den wirklichen Mechanismus zu verstehen, ohne die technische Genauigkeit zu opfern. Keine privaten Daten, keine Anmeldeinformationen, keine sensiblen Pfade.

## So funktioniert es

Jede Episode lebt in `episodios/NNN-topic/` mit:

1. `guion.md` — die grundlegende Erklärung: das Computerkonzept und seine Farmanalogie.
2. `guion-audio.txt` — eine saubere Version für Narration und ElevenReader, ohne Symbole, die schwer zu lesen sind.
3. `audio.mp3` - gesprochenes Audio, wenn es existiert. Neue Audios werden nicht auf GitHub hochgeladen: Das bereits veröffentlichte Video oder die bereits veröffentlichte Episode wird stattdessen verlinkt.
4. `metadatos.md` Titel, Konzept, Analogie, Status und gebrauchsfertige Texte für YouTube und Spotify.

Staaten: `borrador` (Entwurf) → `listo para audio` (bereit für Audio) `publicado` (veröffentlicht).

## Kanäle

- **YouTube:** video/audio mit einem Titel, Beschreibung, Tags und einer Zusammenfassung des Konzepts.
- **Spotify:** Podcast-Episode oder Audiokapsel.
- **ElevenReader:** Natürliche Sprachlesung des sauberen Skripts.

## Die PUBLICABLE-Regel

Wenn Lucas sagt "PUBLICABLE", "dies ist ein veröffentlichbar" oder "markieren Sie dies als veröffentlichbar", wird die Erklärung zu einem formalen Teil des Projekts: ein poliertes Skript mit einem Farm-Beispiel, sauberem Text für audio/ElevenReader und Texten und Metadaten für YouTube und Spotify, gespeichert in diesem repos Itory mit aktualisiertem Index und keine sensiblen Daten.

## Episodenverzeichnis

| Nein. | Titel | Konzept | Status |
|---|---|---|---|
| 001 | xarray: gekennzeichnete Daten, wie markierte Säcke | Beschriftete mehrdimensionale Arrays, Ausrichtung, Zeitzonen | veröffentlicht |

## Auf YouTube veröffentlichte Videos

| Thema: | Video |
|---|---|
| Leichtgewichtige Mittel | https://youtu.be/P5mVeLgltkQ |
| Python, Rust und Go | https://youtu.be/t__FKL9EuqE |
| xarray (Episode 001) | https://youtu.be/xn3Q-1t9P6E |

Hier werden nur die Links zu bereits veröffentlichten Videos aufgezeichnet; Audios werden nicht in GitHub hochgeladen.

## Verknüpfte Notizen (Ideen von zk übernommen, eigener MIT-Code)

Jede Episode trägt Frontmatter mit einem einzigartigen `id`, `tipo` (Typ) und `etiquetas` (Tags) und kann mit anderen verlinken `[[id]]`. Unser eigenes Tool in `herramientas/notas.py` (Ideen nur von zk, kein GPL-Code): `indice` erzeugt `INDICE.md`, `revisar` defekte Verbindungen, Waisen und doppelte Ausweise erkennt, `buscar <tag>` Filter nach Tag und `nueva episodio "<title>"` Erstellt eine aus dem Template ()`plantillas/episodio.md`. Prüfungen: `python3 -m unittest discover herramientas`.

## Was enthalten ist

- Numerierte Episoden mit Skript, sauberer Erzähltext für Audio und Publikationstexte für YouTube, Spotify und ElevenReader.
- Unser eigenes Linked-Notes-Tool ()`herramientas/notas.py`) mit einem generierten Index, einem Breaked-Link-Audit und einer Tagsuche.
- Eine Episodenvorlage, damit jedes neue Stück mit der gleichen Struktur und der gleichen Qualitätskontrolle geboren wird.

## Verwendung

Um eine Episode anzuhören oder zu lesen, gehen Sie in den Ordner unter `episodios/` Öffnen Sie das Skript oder das Audio. Um mit dem Notenindex zu arbeiten:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## Struktur

```text
episodios/NNN-topic/   script, narration, publication and metadata
herramientas/          linked notes (own code, with tests)
plantillas/            new-episode template
```

## Status

Aktives Projekt seit 2026-12-13. Episode 001 (xarray) ist bereits auf YouTube veröffentlicht, ebenso wie die Leichtbauagenten und die oben verlinkten Videos Python, Rust und Go; Die nächsten werden geboren, wenn Lucas ein Thema als PUBLICABLE markiert. Das Veröffentlichen auf YouTube oder Spotify erfordert immer sein Wort, Stück für Stück.

## Autorschaft und Lizenz

Autor: **Lucas Mateo Tabares Franco**. Dieses repos-Itory verwendet zwei Lizenzen, abhängig von der Schicht:

- **Werkzeuge und Code** (`herramientas/`): **MIT** Lizenz.
- **Episodenskripte und Texte**: **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. Sie können sie teilen und anpassen, indem Sie Lucas Mateo Tabares Franco ohne kommerzielle Nutzung gutschreiben und die gleiche Lizenz für abgeleitete Versionen behalten: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en

Details sind in [`LICENSE.md`](LICENSE.md). Das Audio ist nicht in der Textlizenz enthalten: Um es wiederzuverwenden, fragen Sie zuerst den Autor.

## Herkunftsnachweis

Dankeschön **zk-org** und die Mitwirkenden an [zk](https://github.com/zk-org/zk), ein GPL-3.0-Projekt, aus dem nur Linked-Notes-Ideen geerntet wurden. Es wurde kein GPL-Code kopiert; die Implementierung hier ist unsere eigene, unter MIT.

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist frei und Open Source unter seiner Lizenz, und es wird so bleiben. Wenn Sie es nützlich finden und die Arbeit von Lucas Mateo Tabares Franco unterstützen möchten, können Sie eine freiwillige Spende tätigen. Spenden ist nicht erforderlich, um es zu verwenden, kauft keine Funktionen oder Unterstützung und ändert nicht die Lizenz.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Kryptowährungsspende</summary>

- **USDT (BEP20 / BNB Smart Chain Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 Netzwerk; Mindesteinzahlung > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwenden Sie nur das Netzwerk, das für jedes Asset angezeigt wird; das Senden in ein anderes Netzwerk kann zu Geldverlusten führen.
</details>
