# Conceptos Informáticos con Ejemplos de Finca

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

Proyecto editorial y técnico de **Lucas Mateo Tabares Franco**: explicar informática, programación, redes, bases de datos, sistemas, arquitectura y automatización con ejemplos concretos de finca — lotes, café y plátano, viveros, distancias de siembra, cosecha, beneficiadero, insumos, clima, inventario, rutas y veredas.

La analogía de finca ayuda a entender el mecanismo real, sin sacrificar la precisión informática. Cero datos privados, cero credenciales, cero rutas sensibles.

## Cómo funciona

Cada episodio vive en `episodios/NNN-tema/` con:

1. `guion.md` — explicación base: concepto informático y su analogía de finca.
2. `guion-audio.txt` — versión limpia para narración y ElevenReader, sin símbolos difíciles de leer en voz alta.
3. `audio.mp3` — audio narrado, cuando exista. Los audios nuevos no se
   suben a GitHub: se enlaza el video o episodio ya publicado.
4. `metadatos.md` — título, concepto, analogía, estado y textos listos para YouTube y Spotify.

Estados: `borrador` → `listo para audio` → `publicado`.

## Canales

- **YouTube:** video/audio con título, descripción, etiquetas y resumen del concepto.
- **Spotify:** episodio de podcast o cápsula de audio.
- **ElevenReader:** lectura con voz natural del guion limpio.

## Regla PUBLICABLE

Cuando Lucas dice «PUBLICABLE», «esto es un publicable» o «marca esto como publicable», la explicación se convierte en pieza formal del proyecto: guion pulido con ejemplo de finca, texto limpio para audio/ElevenReader, textos y metadatos para YouTube y Spotify, guardado en este repositorio con el índice actualizado y sin datos sensibles.

## Índice de episodios

| N.º | Título | Concepto | Estado |
|---|---|---|---|
| 001 | xarray: datos con etiquetas, como costales rotulados | Arreglos multidimensionales etiquetados, alineación, zonas horarias | publicado |

## Videos publicados en YouTube

| Tema | Video |
|---|---|
| Agentes livianos | https://youtu.be/P5mVeLgltkQ |
| Python, Rust y Go | https://youtu.be/t__FKL9EuqE |
| xarray (episodio 001) | https://youtu.be/xn3Q-1t9P6E |

Aquí solo se registran los enlaces de los videos ya publicados; los
audios no se suben a GitHub.

## Notas enlazadas (cosecha de ideas de zk, codigo propio MIT)

Cada episodio lleva frontmatter con `id` unico, `tipo` y `etiquetas`, y puede
enlazar otros con `[[id]]`. Herramienta propia en `herramientas/notas.py`
(solo ideas de zk, cero codigo GPL): `indice` genera `INDICE.md`,
`revisar` detecta enlaces rotos, huerfanas e IDs duplicados, `buscar
<etiqueta>` filtra por etiqueta y `nueva episodio "<titulo>"` crea desde
plantilla (`plantillas/episodio.md`). Pruebas: `python3 -m unittest
discover herramientas`.

## Qué incluye

- Episodios numerados con guion, narración limpia para audio y textos de
  publicación para YouTube, Spotify y ElevenReader.
- Herramienta propia de notas enlazadas (`herramientas/notas.py`) con
  índice generado, auditoría de enlaces rotos y búsqueda por etiqueta.
- Plantilla de episodio para que cada pieza nueva nazca con la misma
  estructura y el mismo control de calidad.

## Uso

Para escuchar o leer un episodio, entra a su carpeta en `episodios/` y
abre el guion o el audio. Para trabajar el índice de notas:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## Estructura

```text
episodios/NNN-tema/   guion, narración, publicación y metadatos
herramientas/         notas enlazadas (código propio, con pruebas)
plantillas/           plantilla de episodio nuevo
```

## Estado

Proyecto activo desde el 2026-12-13. El episodio 001 (xarray) ya está
publicado en YouTube, igual que los videos de agentes livianos y de
Python, Rust y Go enlazados arriba; los siguientes nacen cuando Lucas
marca un tema como PUBLICABLE. Publicar en YouTube o Spotify siempre
requiere su palabra por pieza.

## Autoría y licencia

Autor: **Lucas Mateo Tabares Franco**. Este repositorio usa dos
licencias, según la capa:

- **Herramientas y código** (`herramientas/`): licencia **MIT**.
- **Guiones y textos** de los episodios: licencia **Creative Commons
  Atribución-NoComercial-CompartirIgual 4.0 Internacional
  (CC BY-NC-SA 4.0)**. Se pueden compartir y adaptar citando a
  Lucas Mateo Tabares Franco, sin uso comercial y manteniendo la misma
  licencia en las versiones derivadas:
  https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es

El detalle está en [`LICENSE.md`](LICENSE.md). El audio no queda
incluido en la licencia de los textos: para reutilizarlo, preguntar
primero al autor.

## Crédito de origen

Gracias a **zk-org** y a los contribuidores de [zk](https://github.com/zk-org/zk), proyecto bajo licencia GPL-3.0, del que se cosecharon solo ideas de notas enlazadas. No se copió código GPL; la implementación aquí es propia bajo MIT.

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>
