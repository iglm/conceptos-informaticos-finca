# Conceitos de informática com exemplos da fazenda

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

Um projeto editorial e técnico de **Lucas Mateo Tabares Franco**: explicar a informática, a programação, as redes, as bases de dados, os sistemas, a arquitectura e a automatização com exemplos concretos das explorações agrícolas — parcelas, café e banana, viveiros, distâncias de plantação, colheita, moinho húmido, factores de produção, clima, inventário, rotas e zonas rurais (*veredas*).

A analogia da fazenda ajuda você a entender o mecanismo real sem sacrificar a precisão técnica. Nem dados privados, nem credenciais, nem caminhos sensíveis.

## Como funciona

Cada episódio vive em `episodios/NNN-topic/` com:

1. `guion.md` — a explicação de base: o conceito de computação e a sua analogia de exploração agrícola.
2. `guion-audio.txt` — uma versão limpa para narração e ElevenReader, sem símbolos que sejam difíceis de ler em voz alta.
3. `audio.mp3` — áudio narrado, quando existe. Novos áudios não são enviados para GitHub: o vídeo ou episódio já publicado está ligado.
4. `metadatos.md` — título, conceito, analogia, estatuto e textos prontos a utilizar para YouTube e Spotify.

Estados: `borrador` (projeto) → `listo para audio` (pronto para áudio) → `publicado` (publicado).

## Canais

- **YouTube:** video/audio com um título, descrição, etiquetas e um resumo do conceito.
- **Spotify:** episódio de podcast ou cápsula de áudio.
- **ElevenReader:** leitura de voz natural do script limpo.

## A regra PUBLICABLE

Quando Lucas diz “ PUBLICABLE ”, “isto é uma publicação” ou “marca isto como publicável”, a explicação torna-se uma peça formal do projeto: um script polido com um exemplo de fazenda, texto limpo para audio/ElevenReader, e textos e metadados para YouTube e Spotify, armazenados neste repos itório com o índice atualizado e sem dados sensíveis.

## Índice de episódios

| Não. | Título | Conceito | Estado |
|---|---|---|---|
| 001 | xarray: dados rotulados, como sacos marcados | Arrays multidimensionais rotulados, alinhamento, fusos horários | publicado |

## Vídeos publicados no YouTube

| Tópico | Vídeo |
|---|---|
| Agentes leves | https://youtu.be/P5mVeLgltkQ |
| Python, Rust e Go | https://youtu.be/t__FKL9EuqE |
| xarray (episódio 001) | https://youtu.be/xn3Q-1t9P6E |

Apenas os links para vídeos já publicados são gravados aqui; áudios não são enviados para GitHub.

## Notas ligadas (ideias colhidas do zk, código MIT próprio)

Cada episódio carrega matéria frontal com um único `id`, `tipo` (tipo) e `etiquetas` (tags), e pode ligar-se a outros com `[[id]]`. Nossa própria ferramenta em `herramientas/notas.py` (ideias apenas de zk, sem código GPL): `indice` gera `INDICE.md`, `revisar` detecta links quebrados, órfãos e identidades duplicadas, `buscar <tag>` filtros por tag e `nueva episodio "<title>"` cria um a partir do modelo (`plantillas/episodio.md`). Ensaios: `python3 -m unittest discover herramientas`.

## O que inclui

- Episódios numerados com um script, texto de narração limpa para textos de áudio e publicação para YouTube, Spotify e ElevenReader.
- Nossa própria ferramenta de notas vinculadas (`herramientas/notas.py`) com um índice gerado, uma auditoria de link quebrado e busca de tags.
- Um modelo de episódio para que cada nova peça nasce com a mesma estrutura e o mesmo controle de qualidade.

## Uso

Para ouvir ou ler um episódio, entre em sua pasta sob `episodios/` e abra o script ou o áudio. Para trabalhar com o índice de notas:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## Estrutura

```text
episodios/NNN-topic/   script, narration, publication and metadata
herramientas/          linked notes (own code, with tests)
plantillas/            new-episode template
```

## Estado

Projeto ativo desde 2026-12-13. Episódio 001 (xarray) já é publicado em YouTube, assim como os agentes leves e os Python, Rust e Go vídeos vinculados acima; os próximos nascem quando Lucas marca um tópico como PUBLICABLE. A publicação em YouTube ou Spotify requer sempre a sua palavra, peça por peça.

## Autoria e licença

Autor: **Lucas Mateo Tabares Franco**. Este repos itory usa duas licenças, dependendo da camada:

- **Ferramentas e código** (`herramientas/`): **MIT** licença.
- **Roteiros de episódios e textos**: **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. Você pode compartilhar e adaptá-los creditando Lucas Mateo Tabares Franco, sem uso comercial e mantendo a mesma licença em versões derivadas: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en

Os detalhes estão em [`LICENSE.md`](LICENSE.md). O áudio não está incluído na licença de texto: para reutilizá-lo, pergunte primeiro ao autor.

## Crédito de origem

Graças a **zk-org** e os contribuidores para [zk](https://github.com/zk-org/zk), um projeto GPL- 3.0 do qual foram colhidas apenas ideias de notas vinculadas. Nenhum código GPL foi copiado; a implementação aqui é nossa, sob MIT.

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é livre e de código aberto sob sua licença, e continuará assim. Se você achar útil e quiser apoiar o trabalho do Lucas Mateo Tabares Franco, você pode fazer uma doação voluntária. Doar não é necessário para usá-lo, não compra recursos ou suporte, e não altera a licença.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Doação de criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede mostrada para cada ativo; o envio em outra rede pode causar perda de fundos.
</details>
