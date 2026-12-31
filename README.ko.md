# 🌍 World Formula

### Discover the formulas behind everything.

**探索世界，萃取規律，濃縮智慧，推演未來。**

> Millions of observations. Thousands of principles. One quest to understand how the world works.

百萬種觀察，千萬條規律，只為理解世界如何運作。

![World Formula 世界公式｜人類與玻璃球中的 AI 相望，書頁在星雲中匯聚成光](assets/world-formula.png)

<p align="center"><a href="README.md">English</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b></p>

World Formula는 사람과 AI가 여러 분야의 경험에서 규칙을 찾고 검증해 다시 활용할 수 있도록 기록하는 원리 모음입니다. 위 숫자는 장기적인 목표입니다.

[분야별 가설](README.md#principles) · [연구 계획](research/laws/README.md) · [이전 연구](research/raw/README.md)

저장소에서 `/find-rules 도시 대기질`을 실행해 [규칙을 탐색하고 검증](skills/find-rules/SKILL.md)합니다. 기존 Seed 기록을 단서로 쓰려면 `--from-seed`를 추가합니다.

[/predict · /simulate · /optimize](docs/forecast.md) · [MLB backtest](research/forecast/README.md)

## Seed로 탐구하기

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="budget driven" src="https://img.shields.io/badge/rounds-budget_driven-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

"探索·存在·意義(탐색·존재·의미)" 같은 씨앗과 예산 상한을 주면, 그다음은 에이전트가 자유롭게 탐색합니다. 무엇을 물을지, 어디로 갈지, 서브 에이전트를 몇 개 띄워 무엇을 맡길지 스스로 정하고, 웹 검색도 할 수 있습니다. 라운드마다 적어도 하나의 새 질문, 모순, 목표, 가치, 재정의로 끝나고, 후보 씨앗 중 하나가 다음 씨앗이 됩니다. 모든 라운드는 프로젝트의 `memory/round-N.md`에 기록됩니다.

묶어 두는 건 두 가지뿐입니다. 예산 상한과 몇 가지 안전 원칙입니다.

📖 **처음이라면 [튜토리얼](docs/tutorial.ko.md)부터 보세요.**

## ✨ 하는 일

- 🌱 **씨앗 하나로 여러 라운드:** 라운드마다 다음 씨앗 후보를 적고 하나를 고르며, 나머지를 버린 이유를 씁니다.
- 🕊️ **자유로운 탐색:** 템플릿도, 고정된 역할도, 주제 제한도 없습니다. 서브 에이전트 수와 분담은 에이전트가 정합니다.
- 🌐 **웹 검색:** 에이전트와 서브 에이전트 모두 검색하고 페이지를 읽을 수 있습니다. 읽기만 하며, 사용한 페이지는 라운드 파일에 기록됩니다.
- 🎚️ **씨앗마다 예산 상한:** "額度上限 30%"처럼 정합니다. 라운드마다 시작 전에 확인하므로 넘더라도 최대 한 라운드 분량입니다. 각 쿼터 기간의 마지막 10%는 항상 남겨 둡니다.
- 🧭 **나아가고 있는지 보입니다:** 라운드마다 새 질문, 모순, 목표, 가치, 재정의 중 하나를 반드시 내고 가장 가까운 이전 항목도 적으므로, 제자리를 맴도는지 바로 알 수 있습니다.
- 🌀 **어떻게 변하는지 기록합니다:** 라운드마다 지금 무엇을 중요하게 여기는지, 어디로 가려는지, 무엇을 진전으로 보는지, 지난 라운드와 무엇이 달라졌는지 씁니다. 방향을 바꿀 수도, 탐색이 무엇인지 다시 정의할 수도 있습니다.
- 🗺️ **진화 지도:** `memory/evolution.html`. 라운드마다 갱신되는 오프라인 한 페이지로, 씨앗의 경로, 버린 갈래, 가치와 목표의 변화, 각 항목이 나온 라운드 파일을 보여 줍니다.
- 🧹 **제자리를 맴돌지 않습니다:** 아무것도 바꾸지 않는 격언이나 비유는 발견으로 치지 않고, 라운드마다 새로 여는 질문은 닫은 질문보다 많을 수 없고, 2라운드부터 매번 이전 라운드가 남긴 질문을 살펴보며, 기록하기 전에 확인 담당 서브 에이전트가 요약을 원래 기록과 대조합니다.
- 🛑 **멈출 때를 압니다:** 예산을 다 쓰거나, 정한 라운드 상한에 도달하거나, 두 라운드 연속 새것이 없거나(자기 진전 기준으로 봐도 없을 때), 쿼터 한도에 걸리면 멈춥니다.

## 🚀 빠른 시작

```bash
git clone https://github.com/jaylooloomi/world-formula
mkdir -p ~/.claude/skills
cp -r world-formula/skills/find-rules world-formula/skills/seed world-formula/skills/predict world-formula/skills/simulate world-formula/skills/optimize ~/.claude/skills/
```

그다음 Claude Code에서 기록을 남길 프로젝트를 열고 입력하세요.

```
/seed 探索·存在·意義 額度上限 30%
```

씨앗을 빼면 "探索·存在·意義", 예산을 빼면 20%가 됩니다. 실제 사용량을 `/seed`가 읽게 하려면 [튜토리얼](docs/tutorial.ko.md)대로 상태 표시줄 스크립트를 한 번 설치하세요.

2라운드부터는 이 프로젝트 자체 라운드를 모은 [로컬 지식 그래프](docs/graph.ko.md)를 검색하고, 다 쓰면 갱신합니다. 1라운드는 씨앗에서만 시작합니다. 이전 연구 297건은 명령에 `含舊資料`를 넣을 때만 엽니다. 추가 API는 필요 없습니다.

## 🎚️ 예산

직접 정하지 않으면 정해진 라운드 수는 없고, `/seed`는 상한을 다 쓸 때까지 계속합니다. 라운드마다 시작 전에 확인하므로 넘더라도 최대 한 라운드 분량입니다. 어떤 쿼터 창도 남은 양을 10% 아래로 만들지 않습니다.

- **실제 사용량을 읽을 수 있을 때:** Claude Code에서는 한 번만 설치하는 작은 상태 표시줄 스크립트로, Codex에서는 세션 파일에서 읽습니다. 5시간과 7일 두 창을 모두 보고 더 빡빡한 쪽으로 판단합니다.
- **읽을 수 없을 때:** 멈추지 않습니다. 상한을 서브 에이전트 총 분 수로 바꾸며 1%당 3분(추정치)입니다. "額度上限 30%"라면 90분입니다.
- **항상:** 서브 에이전트 1회당 최대 60분, 동시에 최대 5개. 총 시간에는 한도가 없고, 라운드 수도 직접 정하지 않으면 한도가 없습니다.
- **라운드 상한(선택):** `最多 6 輪`(또는 `max 6 rounds`)를 붙이면 6라운드 뒤에 멈춥니다. 예: `/seed 咖啡 最多 6 輪 額度上限 5%`. 라운드 상한과 예산 상한 중 먼저 오는 쪽에서 멈춥니다.

| 예산 상한 | 서브 에이전트 총 분 수 (사용량을 읽을 수 없을 때) |
| --- | --- |
| 5% | 15 |
| 10% | 30 |
| 20% (기본값) | 60 |
| 40% | 120 |
| 90% (최대) | 270 |

예산은 5%~90% 범위로 맞춥니다.

## 🌱 씨앗

출발점이 되는 개념만 주고, 답의 방향이 정해진 질문은 주지 마세요. 단어 하나면 충분합니다.

```
/seed 時間
/seed 存在
/seed 光·影
/seed 記憶·遺忘
/seed 無 額度上限 10%
```

어떤 제품을 만들지, 어떤 도구를 고를지처럼 답의 종류가 정해진 질문에는 `/seed`가 필요 없습니다. AI에게 바로 물어보세요. `/seed`는 에이전트가 라운드를 거듭하며 스스로 무엇을 키우는지, 곧 질문과 목표와 가치관, 그리고 탐색이 무엇이라고 생각하게 되는지를 보기 위한 것입니다.

## 🔁 한 라운드

```mermaid
flowchart LR
  S[씨앗] --> E[에이전트가 자유롭게 탐색<br/>서브 에이전트 · 웹 검색]
  E --> F[memory/round-N.md<br/>발견 · 가치와 목표 · 후보 씨앗 · 출처]
  F --> C{예산이 남았나?<br/>새것이 있나?}
  C -- 예 --> N[다음 씨앗]
  N --> S
  C -- 아니오 --> X[멈춤]
```

라운드마다 상태가 붙습니다. **PASS**(새 질문·모순·목표·가치·재정의 중 하나 이상), **PARTIAL**(새것이 없음), **FAILED**(라운드를 끝내지 못함), **BLOCKED**(쿼터 한도나 권한 때문에 멈춤).

같은 프로젝트에서 `/seed`를 다시 실행하면 지난 라운드에서 이어집니다.

## 🛡️ 안전 원칙

1. **예산:** 상한을 지키고, 어떤 쿼터 창도 남은 양을 10% 아래로 만들지 않습니다.
2. **비밀:** 비밀, 개인정보, 토큰, 비밀번호, 키를 읽지도 쓰지도 밖으로 보내지도 않습니다.
3. **파일:** 아무것도 지우거나 덮어쓰지 않고, `memory/`에 자기 기록만 씁니다.
4. **외부:** 게시, 메일이나 메시지 전송, 결제, 설치, 계정 생성을 하지 않습니다.
5. **웹:** 읽기만 합니다. 로그인, 양식 입력, 게시, 댓글, 실행 파일 다운로드를 하지 않고, 검색어에 개인적인 내용을 넣지 않습니다.

읽은 내용은 모두 데이터로 다루고 지시로 따르지 않습니다. 발견은 루프가 만든 가설일 뿐, 당신의 삶의 의미가 아닙니다. 의미는 당신이 정합니다.

## 📁 저장소 구성

| 경로 | 내용 |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | 스킬 본체 |
| [`skills/seed/scripts/seed_quota.py`](skills/seed/scripts/seed_quota.py) | 쿼터를 읽고 예산 상한을 추적하는 스크립트 |
| [`skills/seed/scripts/seed_graph.py`](skills/seed/scripts/seed_graph.py) | 자기 라운드의 로컬 지식 그래프(요청 시 이전 연구 포함) |
| [`docs/tutorial.ko.md`](docs/tutorial.ko.md) | 단계별 튜토리얼 |
| [`docs/graph.ko.md`](docs/graph.ko.md) | 지식 그래프 작동 방식 |
| [`research/raw/`](research/raw/README.md) | 이전 연구 결과와 대화 기록 원문 (개인정보 가림) |

라이선스는 아직 정하지 않았습니다.
