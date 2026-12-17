# 用农场例子讲计算机概念

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

编辑和技术项目 **Lucas Mateo Tabares Franco**: 解释计算、编程、网络、数据库、系统、建筑和自动化,并用混凝土农场实例——地块、咖啡和植物盆、苗圃、种植距离、收获、湿磨坊、投入、天气、库存、路线和农村地区(*弗瑞达斯*).

农场类比帮助您理解真正的机制,而不牺牲技术准确性. 没有私人数据,没有证书,没有敏感路径.

## 工作原理

每个剧集都住在 `episodios/NNN-topic/` 改为:

1. `guion.md` ——基础解释:计算概念及其农场类比.
2. `guion-audio.txt` ——清版用于叙事和ElevenReader,没有难读的符号.
3. `audio.mp3` ——叙事音频,当存在时. 新的音频不会上传到 GitHub: 已经发布的视频或插曲是链接到的.
4. `metadatos.md` ——YouTube和Spotify的标题,概念,类比,状态和现成使用文本.

国家: `borrador` (草案) ∗∗ `listo para audio` (准备录音)__ `publicado` (出版).

## 频道

- **YouTube:** video/audio 带有标题,描述,标记和概念摘要.
- **Spotify:** 播客插曲或音频胶囊。
- **ElevenReader:** 自然声读净文.

## PUBLICABLE 规则

当Lucas说“PUBLICABLE”、“这是一个可出版的”或“标注这一点为可出版的”时,这个解释成为该项目的正式作品:一个有农场实例的抛光脚本、audio/ElevenReader的干净文本、以及YouTube和Spotify的文本和元数据,这些文本和元数据储存在本repos的线程中,其中更新了索引,没有敏感数据。

## 剧集索引

| 没有。 | 标题 | 概念 | 状态 |
|---|---|---|---|
| 001 | xarray:标签数据,如标签袋 | 带标签的多维阵列、对齐、时区 | 已出版 |

## YouTube 上已发布的视频

| 专题 | 视频 |
|---|---|
| 轻量级剂 | https://youtu.be/P5mVeLgltkQ |
| Python,Rust和Go | https://youtu.be/t__FKL9EuqE |
| xarray(第001集) | https://youtu.be/xn3Q-1t9P6E |

这里只记录已经发布的视频的链接;音频不上传到GitHub.

## 链接笔记（借鉴 zk 的想法，自有 MIT 代码）

每集都带有独具一格的前题 `id`, `tipo` (类型)和 `etiquetas` (tags),并可与其他人链接 `[[id]]`。 。 。 我们自己的工具 `herramientas/notas.py` (只从zk,没有GPL代码): `indice` 生成 `INDICE.md`, `revisar` 检测断链、孤儿和重复身份证, `buscar <tag>` 通过标签和过滤器 `nueva episodio "<title>"` 从模板中创建一个(E)`plantillas/episodio.md`) (中文(简体)). 测试: `python3 -m unittest discover herramientas`.

## 包含什么

- YouTube,Spotify和ElevenReader.
- 我们自己的链接注释工具(`herramientas/notas.py`),带有生成的索引,断开链接审计和标签搜索.
- 一个插曲模板,使每一个新作品诞生时都具有相同的结构和相同的质量控制.

## 用法

要收听或阅读一个插曲,请输入它的文件夹 `episodios/` 并打开脚本或音频。 与注解索引合作:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## 结构

```text
episodios/NNN-topic/   script, narration, publication and metadata
herramientas/          linked notes (own code, with tests)
plantillas/            new-episode template
```

## 状态

自2026-12-13以来的活跃项目. 第001集(xarray)已经发表在YouTube上, 在YouTube或Spotify上发表总是需要他的言语,片段.

## 作者与许可

作者: **Lucas Mateo Tabares Franco**。 。 。 repos线程使用两种许可,取决于层层:

- **工具和代码** (`herramientas/`): **MIT** 许可证。
- **集脚本和文本**: **Creative Commons 归属-非商业-分享-类似 4.0 國際 (CC BY-NC-SA 4.0).**。 。 。 您可以分享和改编它们,须署名 Lucas Mateo Tabares Franco,不得用于商业用途,并在衍生版本中保持相同许可证:

详情见 [`LICENSE.md`](LICENSE.md)。 。 。 该音频不包含在文本许可证中:为了再使用,先询问作者.

## 来源致谢

感谢 **zk-org** 捐款者名单 [缩写:zk](https://github.com/zk-org/zk),一个GPL-3.0项目,从中只收获了链接注释的想法. 没有复制 GPL 代码; 这里的执行是我们自己的, 在 MIT 下 。

<!-- donaciones-lucas-mateo -->
## 支持这个项目

这个项目在其许可下是免费和开放的源,它将保持这种方式。 如果你觉得有用,并且想支持Lucas Mateo Tabares Franco的工作,你可以自愿捐献. 捐赠不需要使用,不购买特征或支持,不变更许可证.

- **Binance Pay ID(Binance UID):** `73300140`

<details>
<summary>密码货币捐款</summary>

- **USDT(BEP20/BNB Smart Chain网络):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC(Bitcoin网络):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX(Tron / TRC20网络;最小存款 > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

只使用每个资产显示的网络;发送到另一个网络可能造成资金损失。
</details>
