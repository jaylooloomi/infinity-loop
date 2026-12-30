# /seed 지식 그래프

<p><a href="graph.md">English</a> · <a href="graph.zh-TW.md">繁體中文</a> · <a href="graph.ja.md">日本語</a> · <b>한국어</b></p>

`/seed`는 자기 라운드를 작은 로컬 그래프로 묶어, 뒤 라운드가 앞의 발견, 열린 질문, 각 라운드가 맡은 질문을 찾을 수 있게 합니다. Python 3.8 이상의 표준 라이브러리만 쓰며 네트워크, 키, 벡터 데이터베이스, 유료 API가 필요 없습니다. 탐색 자체는 평소처럼 모델 쿼터를 씁니다.

## 기본값: 자기 라운드만

기본적으로 이 프로젝트 `memory/`의 라운드 파일만 읽습니다. 1라운드는 씨앗에서만 시작하며 이전 결론을 읽지 않습니다. 2라운드부터는 이 프로젝트가 이미 쓴 내용을 검색합니다.

스킬에는 이전 연구의 색인도 들어 있습니다. [`research/raw/`](../research/raw/)의 문서 297건 전부(이전 Project INFINITY 라운드와 메모, 그 밖에 가져온 자료)입니다. 명령에 `含舊資料`(또는 `with archive`)를 넣지 않으면 열지 않습니다.

```
/seed 探索·存在·意義 含舊資料 額度上限 30%
```

이 스위치는 그 실행에만 적용됩니다. 라운드 파일마다 `archive: off` 또는 `archive: on`이 적힙니다.

## 명령

프로젝트 폴더에서 실행합니다. 개인 설치 예:

```bash
GRAPH="$HOME/.claude/skills/seed/scripts/seed_graph.py"
python3 "$GRAPH" query 'meaning'            # 자기 라운드만
python3 "$GRAPH" query 'R1-Q1'              # 항목 하나와 양방향 연결
python3 "$GRAPH" sync                       # memory/.seed-graph.json 갱신
python3 "$GRAPH" query --archive 'raw:MEMORY#L10'   # 스위치를 켰을 때만
python3 "$GRAPH" sync --archive
```

검색은 내보낸 파일이 오래돼도 최신 라운드 파일을 직접 읽습니다. 기본 5건, 최대 50건을 돌려줍니다. 정확한 ID를 주면 양방향 연결을 돌려줍니다. `via`는 관계 이름이고, `incoming:`은 다른 항목이 그것을 가리킨다는 뜻입니다. `picked_up` 연결은 어떤 라운드가 앞의 어느 질문을 맡았는지 보여 줍니다. 주제 태그는 스위치를 켰을 때만 붙습니다.

`sync`는 PASS나 PARTIAL 라운드를 쓴 뒤 실행하며 `memory/.seed-graph.json`을 안전하게 다시 씁니다. 이 파일은 다시 만들 수 있지만 연구 내용이 들어 있을 수 있으니 공개하지 마세요. 알아보지 못하는 파일은 덮어쓰지 않습니다.

## 진화 지도

`sync`는 `memory/evolution.html`도 씁니다. 외부 리소스를 쓰지 않는 오프라인 페이지입니다. 라벨 언어는 `--lang zh-TW`, `ja`, `ko`, `en`으로 고릅니다. 씨앗의 경로와 버린 후보, `## Values & goals`의 변화, 목표·가치·재정의, 맡거나 보류하거나 닫은 질문, 방향 전환, 각 항목의 출처 파일을 보여 줍니다. 멈춘 이유(라운드 상한 도달 등)는 마지막 라운드에 표시됩니다. 자기가 쓰지 않은 `evolution.html`은 덮어쓰지 않습니다.

## 읽는 것

- **라운드 파일:** 제목 다음 줄이 `status: PASS` 또는 `status: PARTIAL`인 파일. F·Q·C·G·V·D 항목, `## Values & goals`, `## Next seed`의 고른 씨앗과 후보, 한 줄 방향 전환, `closest earlier`, `related: raw:…` 인용(스위치를 켰을 때만 유지), 닫히거나 보류된 질문, `## Picked up`(`picked up R1-Q2` 또는 `none · why: …`)을 읽습니다.
- **이전 연구(스위치를 켰을 때만):** [`sources.txt`](../skills/seed/data/sources.txt)의 문서마다 노드 하나, 그리고 `[FACT]` 같은 태그 줄과 번호 붙은 질문. 대화와 스냅숏은 제목만 색인하고 스크립트는 실행하지 않습니다. 라벨은 원저자의 주장이며 이 도구가 검증하지 않았습니다.
- 그래프는 단서 찾기를 돕는 것뿐입니다. 기준은 Markdown 라운드 파일이며 /seed의 다른 규칙은 모두 그대로입니다.

## 다시 만들기(관리자용)

저장소 루트에서 실행합니다. 새 자료를 목록에 넣기 전에 공개해도 되는지 확인하세요.

```bash
ls research/raw | grep -v '^README.md$' | sed 's#^#research/raw/#' | LC_ALL=C sort > skills/seed/data/sources.txt
python3 skills/seed/scripts/seed_graph.py build
python3 -B -m unittest discover -s skills/seed/scripts
git diff --check
```
