# 🌍 World Formula

### Discover the formulas behind everything.

**세상을 탐구하고 규칙을 찾아 지혜를 압축하고 미래를 예측합니다.**

> Millions of observations. Thousands of principles. One quest to understand how the world works.

수많은 관찰과 원리로 세상이 움직이는 방식을 이해합니다.

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="license MIT"></a>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Claude_Code-skills-D97757" alt="Claude Code skills">
  <a href="tests"><img src="https://img.shields.io/badge/tests-15%20passing-brightgreen" alt="tests 15 passing"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/lang-English-green" alt="English"></a>
  <a href="README.zh-TW.md"><img src="https://img.shields.io/badge/lang-%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-green" alt="繁體中文"></a>
  <a href="README.ja.md"><img src="https://img.shields.io/badge/lang-%E6%97%A5%E6%9C%AC%E8%AA%9E-green" alt="日本語"></a>
</p>

<p align="center"><img src="assets/hero.webp" alt="World Formula ｜성운 속에서 마주 보는 사람과 AI" width="100%"></p>

[빠른 시작](#quick-start) · [웹에서 체험하기](https://jaylooloomi.github.io/world-formula/?lang=ko)

World Formula는 사람과 AI가 여러 분야의 경험에서 규칙을 찾고 검증해 다시 활용할 수 있도록 기록하는 원리 모음입니다. 위 숫자는 장기적인 목표입니다.

[분야별 원리](#principles) · [연구 계획](research/laws/README.md) · [Seed](#seed) · [이전 연구](research/raw/README.md)

<a id="quick-start"></a>

## 빠른 시작

Git, Python 3.9 이상, Claude Code가 필요합니다. 다음 명령으로 스킬 다섯 개를 설치하고 `world-formula` 폴더에서 새 Claude Code 세션을 여세요.

```bash
git clone https://github.com/jaylooloomi/world-formula
cd world-formula
mkdir -p ~/.claude/skills
cp -R skills/find-rules skills/seed skills/predict skills/simulate skills/optimize ~/.claude/skills/
```

먼저 야구 사례에서 승률을 조금 바꾸면 예측이 달라지는지 확인해 보세요. 각 명령은 따로 실행할 수 있습니다. `--from-seed`를 쓰려면 먼저 Seed 탐구 기록을 만드세요.

```text
/simulate mlb-win 승률 50%, 51.55%, 52% 비교
/seed 도시 대기질 최대 3회
/find-rules 도시 대기질 --from-seed
/predict mlb-win 다음 시즌 승리가 패배보다 많을까
/optimize mlb-win 목표 1, 예산 3, 대안 52% 비용 2, 56% 비용 4
```

[Find Rules](skills/find-rules/SKILL.md)는 출처를 확인할 수 있는 사례에서 규칙을 찾아 별도 데이터로 검증하고 로컬 [원리 모음](principles/README.md)과 네 언어의 색인을 갱신합니다. 기존 탐구 기록은 질문을 정하는 데만 쓰며 검증 표본에서 제외합니다. AI 서비스 없이 [예제를 재현](principles/README.md)할 수도 있습니다.

[Predict](skills/predict/SKILL.md)로 예측과 전제를 기록하고 [Simulate](skills/simulate/SKILL.md)로 조건을 비교하세요. [Optimize](skills/optimize/SKILL.md)는 제시한 선택지 중 예산 안에서 목표를 달성하는 가장 저렴한 방법을 찾습니다. 결과가 나오면 기록하고 예측이 빗나간 이유를 조사하세요.

현재는 변수 하나의 기준값으로 두 결과 중 하나를 예측합니다. 조건을 바꾼 시뮬레이션만으로 인과관계를 입증할 수 없습니다. [과거 사례 90건](research/forecast/README.md)에서 규칙을 받은 AI가 한 건 더 맞혔지만 꾸준한 개선을 입증하기에는 부족했습니다. [예측 기록부 사용법](docs/forecast.md)

<a id="principles"></a>

## 분야별 원리

짧은 암기 문구, 조건식, 알고리즘, 수학 모형 등 특정 상황에서 유용한 방법을 기록합니다. 첫 표는 검증할 가설입니다. 두 번째 표는 별도 연구에서 학습 데이터의 다수 범주를 항상 선택한 기준과 규칙을 비교합니다. 다른 표본에서도 개선이 재현되는지 확인해야 합니다.

<!-- world-formula:index -->

| ID | 분야 | 후보 공식 | 평가 지표 |
|---|---|---|---|
| P01 | 대인 관계 | 질문, 가벼운 농담, 장난, 호감 표현, 진심, 마무리 | 서로의 의향과 만족도. 양쪽의 동의를 전제로 하며 불편하면 멈추세요. |
| P02 | 영업 | 필요 파악, 가치 제시, 의문 해소, 계약 | 계약률 |
| P03 | 숏폼 영상 | 시선 끌기, 궁금증, 전개, 반전, 보상 | 완주율과 공유율 |
| P04 | 창업 | 문제 발견, 검증, 해결, 유료화, 반복 | 결제율과 유지율 |
| P05 | 학습 | 이해, 인출, 실수, 교정, 간격 두기 | 지연 검사 정답률 |
| P06 | 글쓰기 | 갈등, 기대, 장애물, 전환, 해소 | 완독률 |
| P07 | 게임 설계 | 목표, 도전, 피드백, 성장, 반복 | 유지율 |
| P08 | 광고 | 주목, 공감, 증거, 행동 | 전환율 |
| P09 | 디버깅 | 재현, 격리, 원인 파악, 수정, 회귀 테스트 | 수정 시간과 성공률 |
| P10 | AI 에이전트 | 분해, 실행, 검증, 수정, 기억 | 작업 성공률과 비용 |
| P11 | 과학 연구 | 이상 발견, 가설, 구별, 실험, 갱신 | 새 데이터 예측 정확도 |
| P12 | 제품 설계 | 수요, 장애물, 단순화, 피드백, 개선 | 작업 완료율 |

#### 별도 검증 데이터로 평가한 결과

| 연구 | 조건 → 예측 | 정답 수 / 전체 | 기준 정답 수 | 결과 |
|---|---|---|---|---|
| [야구 · mlb-win](principles/studies/mlb-win.json) | `win_pct > 51.55` → 다음 시즌 승리가 패배보다 많음 | 60 / 90 | 48 | 이번 표본에서 개선 |
| [뉴욕 대기질 · nyc-air-1973](principles/studies/nyc-air-1973.json) | `temp_F > 82` → 당일 오존 농도가 50 ppb 초과 | 48 / 55 | 38 | 이번 표본에서 개선 |

<!-- /world-formula:index -->

P01은 서로 원할 때만 적용합니다. 농담이나 호감 표현은 생략할 수 있습니다. 상대가 거절하거나 불편해하면 멈추세요.

### 원리를 어떻게 검증할까요?

P05를 예로 들어 학습자를 무작위로 두 집단에 배정합니다. 한쪽은 교재를 다시 읽고 다른 쪽은 기억을 되살려 답하고 틀린 부분을 고친 뒤 다음 날 다시 시도합니다. 교재와 총 학습 시간을 동일하게 맞추고 일주일 후 새로운 문제로 비교합니다. 효과가 있다면 단계를 하나씩 빼면서 어떤 과정이 중요한지 확인합니다.

## 프로젝트 구성과 연구 방향

| 기능 | 내용 |
|---|---|
| 발견 | [Find Rules](skills/find-rules/SKILL.md)로 기준값을 찾고 검증 결과를 저장합니다. |
| 탐구 | [Seed](skills/seed/SKILL.md)가 매회 `memory/round-N.md`에 기록합니다. |
| 기억 | 두 번째부터 [지식 그래프](docs/graph.ko.md)로 과거 기록을 검색합니다. |
| 추출 | [명령어 집합](research/cognitive-instruction-set/README.md)과 [여덟 가지 연산](research/cognitive-instruction-set/eight-operations.md)으로 방법을 간결하게 표현합니다. |
| 검증 | [실험 기록](research/cognitive-instruction-set/experiment-08.md)과 [연구 계획](research/laws/README.md)에서 비교 조건과 남은 질문을 확인합니다. |
| 이력 | [INFINITY](research/raw/README.md)에 이전 연구를 보관합니다. |

먼저 한 분야에서 효과와 반례를 찾습니다. 그다음 규칙을 고정하고 다른 분야의 새로운 사례로 검증합니다. 출처, 적용 조건, 비교 대상, 실패 사례와 수정 이력을 남깁니다.

<a id="seed"></a>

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

### Seed 실행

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

## 라이선스

MIT입니다. 작성자 표시와 원본 링크만 남기면 자유롭게 사용, 수정, 상업적 이용을 할 수 있습니다. 전문은 [LICENSE](LICENSE)를 참고하세요.

MIT는 이 프로젝트 자체의 코드와 글에만 적용됩니다. 서드파티 파일은 원래 라이선스를 유지합니다. `site/`의 Cinzel 글꼴은 [SIL Open Font License](site/OFL.txt), `site/cosmos/`에 포함된 three.js는 해당 [MIT 라이선스](site/cosmos/LICENSE)를 따릅니다.
