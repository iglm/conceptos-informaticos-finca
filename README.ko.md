# 농장 예시로 배우는 컴퓨터 개념

<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

편집 및 기술 프로젝트 **Lucas Mateo Tabares Franco**: 콘크리트 농장 예제와 컴퓨팅, 프로그래밍, 네트워크, 데이터베이스, 시스템, 아키텍처 및 자동화 설명 - 플로트, 커피 및 플래튼, 보육, 심는 거리, 수확, 젖은 밀, 입력, 날씨, 재고, 경로 및 농촌 지구 (*언어: 영어*).

농장 아날로그는 기술적인 정확도를 희생하지 않고 실제 메커니즘을 이해하는 데 도움이됩니다. 개인 데이터 없음, credentials 없음, 과민한 경로.

## 작동 방식

각 에피소드 생활 `episodios/NNN-topic/` 으로:

1. `guion.md` — 기초 설명: 컴퓨팅 개념과 그것의 농장 아날로그.
2. `guion-audio.txt` — narration와 ElevenReader를 위한 청결한 버전, aloud를 읽는 단단한 상징 없이.
3. `audio.mp3` — narrated 오디오, 그것이 존재할 때. 새로운 오디오는 GitHub에 업로드되지 않습니다: 이미 게시 된 비디오 또는 에피소드는 대신 연결됩니다.
4. `metadatos.md` - YouTube 및 Spotify에 대한 제목, 개념, 아날로그, 상태 및 사용 텍스트.

미국: `borrador` (초안) → `listo para audio` (오디오를 위한 읽음) → `publicado` (출판).

## 채널

- **YouTube:** video/audio 제목, 설명, 태그 및 개념 요약.
- **Spotify:** 팟캐스트 에피소드 또는 오디오 캡슐.
- **ElevenReader:** 깨끗한 스크립트의 자연스러운 음성 판독.

## PUBLICABLE 규칙

Lucas가 "PUBLICABLE"라고 말했을 때, "이 출판 가능한"또는 "이 글을 게시 할 수 있음"라고 설명은 프로젝트의 형식 조각이된다: 농장 예와 광택 된 스크립트, audio/ElevenReader에 대한 깨끗한 텍스트 및 YouTube 및 Spotify에 대한 메타 데이터,이 repos 저장소에 저장 색인 업데이트 및 민감한 데이터.

## 에피소드 색인

| 이름 * | 이름 * | (주)디지 | (주) |
|---|---|---|---|
| 001 | xarray: 태그 희생처럼 라벨 데이터 | 레테르를 붙이는 다차원 배열, 줄맞춤, 시간대 | 관련 기사 |

## YouTube에 게시된 동영상

| 팟캐스트 | (주)디지 |
|---|---|
| 경량제 | https://youtu.be/P5mVeLgltkQ |
| Python, Rust 및 Go | https://youtu.be/t__FKL9EuqE |
| xarray (episode 001) | https://youtu.be/xn3Q-1t9P6E |

이미 게시 된 동영상에 대한 링크 만 여기에 기록됩니다. 오디오는 GitHub에 업로드되지 않습니다.

## 연결 노트 (zk에서 얻은 아이디어, 자체 MIT 코드)

각 에피소드는 frontmatter를 독특하게 운반합니다 `id`, `tipo` (유형) 및 `etiquetas` (tags), 다른 사람에게 연결할 수 있습니다 `[[id]]`... 우리의 자신의 도구에 `herramientas/notas.py` (zk에서만, GPL 코드 없음): `indice` 제품정보 `INDICE.md`, `revisar` 끊긴 링크, orphans 및 중복 ID를 감지, `buscar <tag>` 태그로 필터 및 `nueva episodio "<title>"` 템플릿에서 하나를 만듭니다 (`plantillas/episodio.md`). 시험: `python3 -m unittest discover herramientas`.

## 포함 내용

- YouTube, Spotify 및 ElevenReader에 대한 오디오 및 출판 텍스트에 대한 스크립트가있는 수화 된 에피소드.
- 우리의 자신의 링크 - 참고 도구 (`herramientas/notas.py`) 생성된 색인으로, 부서지는 연결 감사 및 꼬리표 수색.
- 에피소드 템플릿 그래서 모든 새로운 조각은 같은 구조와 같은 품질 관리와 함께 태어났습니다.

## 사용법

에피소드를 읽거나 읽으려면 아래 폴더로 이동하십시오. `episodios/` 그리고 스크립트나 오디오를 엽니다. 메모 인덱스로 작업하려면:

```bash
python3 herramientas/notas.py indice
python3 herramientas/notas.py revisar
python3 -m unittest discover herramientas
```

## 구조

```text
episodios/NNN-topic/   script, narration, publication and metadata
herramientas/          linked notes (own code, with tests)
plantillas/            new-episode template
```

## 상태

2026-12-13 이후 활성 프로젝트. 에피소드 001 (xarray) 이미 YouTube에 게시 되었으므로 가벼운 시약과 Python, Rust 및 Go 비디오가 위 링크되어 있습니다. 다음 것들은 Lucas가 PUBLICABLE로 주제를 표시 할 때 태어났습니다. YouTube 또는 Spotify의 출판은 항상 그의 단어, 조각을 필요로한다.

## 저작권 및 라이선스

저자: **Lucas Mateo Tabares Franco**... 이 repos itory는 층에 따라서 2개의 licences를, 이용합니다:

- **도구 및 코드** (`herramientas/`): **MIT** licence입니다.
- **에피소드 스크립트 및 텍스트**: **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 국제 (CC BY-NC-SA 4.0)**... Lucas Mateo Tabares Franco를 신용하고, 상업적인 사용 없이 그리고 유래물 버전에 동일한 면허를 지키기 위하여 그(것)들을 공유하고 적응할지도 모릅니다: https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en

상세 정보 [`LICENSE.md`](LICENSE.md)... 오디오는 텍스트 라이센스에 포함되지 않습니다. 재사용하려면 먼저 저자에게 문의하십시오.

## 출처 크레딧

이름 * **zk-org** 그리고 기여자 [뚱 베어](https://github.com/zk-org/zk), GPL- 3.0 프로젝트는 연결 노트 아이디어 만 수확했다. GPL 코드가 복사되지 않았습니다. 여기에 구현은 MIT 아래 자체입니다.

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 지원하기

이 프로젝트는 라이센스에 따라 무료 및 오픈 소스이며, 그 방법을 유지할 것입니다. 당신이 유용하고 Lucas Mateo Tabares Franco의 작업을 지원하려는 경우, 당신은 배운 기부를 만들 수 있습니다. 기부는 그것을 사용할 필요가 없습니다, 기능을 구입하지 않습니다 또는 지원, 그리고 라이센스를 변경하지 않습니다.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT (BEP20/BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron/TRC20 네트워크; 최소한도 예금 > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용; 다른 네트워크에 전송은 자금의 손실을 일으킬 수 있습니다.
</details>
