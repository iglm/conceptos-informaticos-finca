# 農場の例で学ぶコンピュータ概念

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

編集と技術プロジェクト **Lucas Mateo Tabares Franco**: 計算、プログラミング、ネットワーク、データベース、システム、アーキテクチャ、およびコンクリートファーム例による自動化 — プロット、コーヒー、プランテンド、苗圃場、収穫量、湿式ミル、入力、天気、在庫、ルート、農村地区()*ヴェルダス*).

農場のアナログは技術的な正確さを犠牲にしないで実質のメカニズムを理解するのを助けます。 プライベートデータ、資格情報なし、機密パスなし。

## 仕組み

それぞれのエピソードが生きています。 `episodios/NNN-topic/` と:

1. `guion.md` — 基本説明: コンピューティングの概念とその農場のアナログ。
2. `guion-audio.txt` — ナレーションとElevenReaderのきれいなバージョンで、アラウドを読みにくいシンボルはありません。
3. `audio.mp3` — ナレーションされたオーディオ、それが存在するとき。 新しいオーディオはGitHubにアップロードされていません: 既に公開されたビデオやエピソードは、代わりにリンクされています.
4. `metadatos.md` — YouTubeおよびSpotifyのためのタイトル、概念、アナログ、状態および既製のテキスト。

アメリカ: `borrador` (ラフト) → `listo para audio` (音声の読み込み) → `publicado` (公開).

## チャンネル

- **YouTube:** video/audio は、タイトル、説明、タグ、コンセプトの要約を持ちます。
- **Spotify:** podcastのエピソードまたはオーディオカプセル。
- **ElevenReader:** きれいなスクリプトの自然な声読書。

## PUBLICABLE ルール

Lucas が “PUBLICABLE ”, “これは公開可能である” または “公開可能としてこれをマーク”, 説明は、プロジェクトの正式な部分になります。: ファーム例と研磨スクリプト, audio/ElevenReader のきれいなテキスト, YouTube と Spotify のテキストとメタデータ, 更新されたインデックスと、機密データなしのこの repos に格納.

## エピソード索引

| いいえ。 | タイトル | コンセプト | ステータス |
|---|---|---|---|
| 001 | xarray: ラベル付きデータ, タグ付き袋のような | ラベル付き多次元配列、アライメント、タイムゾーン | 出版論文 |

## YouTube 公開動画

| トピック | ビデオビデオ |
|---|---|
| 軽量の代理店 | https://youtu.be/P5mVeLgltkQ |
| Python、RustおよびGo | https://youtu.be/t__FKL9EuqE |
| xarray (episode 001) | https://youtu.be/xn3Q-1t9P6E |

既に公開された動画へのリンクのみがここに記録されます。音声はGitHubにアップロードされていません。

## リンクノート（zk から得たアイデア、自前の MIT コード）

各エピソードは、ユニークなフロントマッターを運ぶ `id`, `tipo` (タイプ)および `etiquetas` (タグ) 他者とリンクできる `[[id]]`.. 当社の独自のツール `herramientas/notas.py` (zk のみの zk の GPL コードだけ の ideas): `indice` 生成する `INDICE.md`, `revisar` 壊れたリンク、孤児および重複したIDを検出し、 `buscar <tag>` タグとタグでフィルタ `nueva episodio "<title>"` テンプレートから作成します。`plantillas/episodio.md`)。 試験: `python3 -m unittest discover herramientas`.

## 含まれるもの

- YouTube、SpotifyおよびElevenReaderのための音声および出版物のテキストのためのスクリプト、きれいなナレーションのテキストが付いている番号を付けられたエピソード。
- 独自のリンクノートツール(`herramientas/notas.py`) 生成されたインデックス、壊れたリンクの監査とタグの検索。
- エピソードテンプレートなので、すべての新しい部分は同じ構造と同じ品質管理で生まれます。

## 使い方

エピソードを聴くか、読んだりするには、下のフォルダに移動します `episodios/` スクリプトまたはオーディオを開きます。 メモのインデックスを使用するには:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## 構成

```text
episodios/NNN-topic/   script, narration, publication and metadata
herramientas/          linked notes (own code, with tests)
plantillas/            new-episode template
```

## 状態

2026-12-13以来の活動的なプロジェクト。 Episode 001 (xarray) は、YouTube に既に公開されています。Python 、Rust 、Go および Go の動画は上記にリンクされています。Lucas が PUBLICABLE というトピックをマークしたときに、次のものが生まれます。 YouTube または Spotify で公開するには、常に彼の単語、部分を部分別に要求します。

## 著者とライセンス

著者: **Lucas Mateo Tabares Franco**.. このreposの理論は層によって2つの免許証を使用します:

- **ツールとコード** (`herramientas/`): **MIT** ライセンス。
- **エピソードスクリプトとテキスト**: **Creative Commons Attribution-NonCommercial-ShareAlike 4.0インターナショナル(CC BY-NC-SA 4.0)**.. Lucas Mateo Tabares Francoを共有し、それらに適応することができます。, 商用使用せず、派生物的なバージョンで同じライセンスを維持: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en

詳細はこちら [`LICENSE.md`](LICENSE.md).. 音声はテキストのライセンスに含まれていません。再利用するには、最初に著者に尋ねます。

## 出典クレジット

ありがとうございます。 **zk-org** そして、コントリビューターに [ツク](https://github.com/zk-org/zk)GPL- 3.0プロジェクトは、リンクノートのアイデアだけを収穫しました。 GPLコードはコピーされていません。ここでの実装は、MITの下にあります。

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトは、そのライセンスの下で無料でオープンソースであり、その方法にとどまります。 Lucas Mateo Tabares Francoの作業をサポートしたいと便利だとしたら、自発的な寄付をするかもしれません。 寄付は使用する必要はありません。, 機能やサポートを購入せず、ライセンスを変更しません。.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>仮想通貨の寄付</summary>

- **USDT (BEP20/BNB Smart Chainネットワーク):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoinネットワーク):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron/TRC20ネットワーク;最低の沈殿物> 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各アセットのネットワークのみを使用して、別のネットワークに送信すると、資金の損失が発生する可能性があります。
</details>
