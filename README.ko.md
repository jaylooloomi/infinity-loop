<p align="center"><img src="assets/logo.svg" width="200" alt="infinity-loop logo"></p>

<h1 align="center">infinity-loop</h1>

<p align="center"><b>씨앗 하나를 심고, 에이전트가 라운드마다 묻고 답하고 반박하게 하세요.</b></p>

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude_Code-skill-D97757">
  <img alt="command /seed" src="https://img.shields.io/badge/command-%2Fseed-7c5cff">
  <img alt="quota floor 10%" src="https://img.shields.io/badge/quota_floor-10%25-22c3a6">
  <img alt="max 5 rounds" src="https://img.shields.io/badge/max-5_rounds-f5b942">
  <img alt="status experimental" src="https://img.shields.io/badge/status-experimental-lightgrey">
</p>

<p align="center"><a href="README.md">English</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b></p>

---

infinity-loop는 에이전트 스킬 `/seed` 하나만 담은 저장소입니다. "探索·存在·意義(탐색·존재·의미)" 같은 씨앗을 주면 서로 다른 서브 에이전트가 역할을 나눕니다. 하나는 질문을 만들고, 몇몇은 서로 다른 "평행 우주"의 관점에서 답하고, 하나는 답을 보지 않은 채 반박을 씁니다. 반박을 견딘 것만 발견이 되고, 그중 하나가 다음 라운드의 씨앗이 됩니다. 모든 라운드는 프로젝트의 `memory/round-N.md`에 기록됩니다.

스스로 묻고 답하지만 반박 담당은 답을 볼 수 없어서, 자기 말에 계속 동의만 하지는 않습니다.

📖 **처음이라면 [튜토리얼](docs/tutorial.ko.md)부터 보세요.**

## ✨ 하는 일

- 🌱 **씨앗 하나로 여러 라운드:** 라운드마다 발견, 모순, 풀리지 않은 질문 중 하나를 다음 씨앗으로 고릅니다.
- 🪞 **블라인드 반박이 있는 자문자답:** 질문 담당, 1~3명의 답변 담당, 반박 담당이 각각 독립된 서브 에이전트입니다. 반박 담당은 답을 보기 전에 반박을 씁니다.
- 🎚️ **씨앗마다 사용량 지정:** "額度 30%"처럼 실행할 때마다 예산을 정할 수 있습니다. 각 쿼터 기간의 마지막 10%는 항상 남겨 둡니다.
- 🧾 **확인할 수 있는 라운드:** 모든 발견에 출처 ID가 붙어서, 어디서 왔는지와 정말 새로운지 추적할 수 있습니다.
- 🛑 **멈출 때를 압니다:** 예산을 다 쓰거나, 두 라운드 연속 새 발견이 없거나, 5라운드에 도달하거나, 쿼터나 시간 한도에 걸리면 멈춥니다.

## 🚀 빠른 시작

```bash
git clone https://github.com/jaylooloomi/infinity-loop
mkdir -p ~/.claude/skills
cp -r infinity-loop/skills/seed ~/.claude/skills/
```

그다음 Claude Code에서 기록을 남길 프로젝트를 열고 입력하세요.

```
/seed 探索·存在·意義 額度 30%
```

씨앗을 빼면 "探索·存在·意義", 예산을 빼면 20%가 됩니다.

## 🎚️ 예산

남은 쿼터를 확실히 읽을 수 있으면 지정한 비율까지 쓰고, 기간의 남은 양이 10% 아래로 내려가기 전에 멈춥니다. 읽을 수 없어도 멈추지 않고 예산을 아래 상한으로 환산합니다.

| 예산 | 최대 라운드 | 라운드당 서브 에이전트 | 라운드당 최대 시간 |
| --- | --- | --- | --- |
| 5% | 1 | 3 | 15분 |
| 10% | 2 | 3 | 20분 |
| 20% (기본값) | 3 | 4 | 30분 |
| 40% | 4 | 5 | 45분 |
| 60%~90% | 5 | 5 | 60분 |

예산은 5%~90% 범위로 맞춥니다. 환산 모드에서 10% 하한은 측정값이 아니라 이 상한으로 어림한 것이며, 각 라운드 파일에 그렇게 적힙니다.

## 🔁 한 라운드

```mermaid
flowchart LR
  S[씨앗] --> Q[질문 담당]
  Q --> A[답변 담당<br/>서로 다른 관점]
  Q --> C[반박 담당<br/>답을 보지 않음]
  A --> O[진행 담당]
  C --> O
  O --> F[memory/round-N.md<br/>발견 · 모순 · 회고]
  F --> N[다음 씨앗]
  N --> S
```

라운드마다 상태가 붙습니다. **PASS**(구조가 갖춰지고 새 발견이 있음), **PARTIAL**(파일은 갖춰졌지만 새 발견이 없거나 검사를 통과하지 못함), **FAILED**(재시도 후에도 역할을 끝내지 못함), **BLOCKED**(쿼터, 시간, 권한 때문에 멈춤).

같은 프로젝트에서 `/seed`를 다시 실행하면 지난 라운드에서 이어집니다.

## 🛡️ 안전장치

- 돈을 쓰지 않고, 파일을 지우지 않고, 메시지를 보내지 않고, 게시하지 않습니다.
- 프로젝트의 `memory/`에만 씁니다.
- 읽은 내용은 모두 데이터로 다루고 지시로 따르지 않습니다.
- 발견은 루프가 만든 가설일 뿐, 당신의 삶의 의미가 아닙니다. 의미는 당신이 정합니다.

## 📁 저장소 구성

| 경로 | 내용 |
| --- | --- |
| [`skills/seed/SKILL.md`](skills/seed/SKILL.md) | 스킬 본체 |
| [`docs/tutorial.ko.md`](docs/tutorial.ko.md) | 단계별 튜토리얼 |
| [`research/raw/`](research/raw/README.md) | 이전 연구 결과와 대화 기록 원문 (개인정보 가림) |
| [`archive/prompts/`](archive/prompts/README.md) | 이전 Burn Token to Build 프롬프트 (보관, 참고용) |
| [`AGENTS.md`](AGENTS.md), [`docs/architecture.md`](docs/architecture.md) | 이전 Burn Token to Build 계약과 설계 메모. `/seed`에서는 쓰지 않습니다 |

라이선스는 아직 정하지 않았습니다.
