# ⚙️ 책 저술 하네스 연동 계획서 (`harness-input-plan.md`)

> **목적**: `academic-research-skills`로 완성한 검증된 책 설계서([`book-outline.md`](book-outline.md))를 중간과제에서 구축한 **7인 다중 에이전트 책 저술 하네스([`book-writer`](.claude/skills/book-writer/SKILL.md))**에 무손실 입력(Input)하여 위키독스(WikiDocs) 단행본을 자동 집필·검증·배포하는 데이터 흐름을 정의한다.

---

## 1. 하네스 연동 데이터 흐름 (Blueprint ➔ 7인 에이전트 오케스트라 ➔ WikiDocs)

```text
[ARS 검증 산출물]                  [하네스 단일 진실 공급원 (SoT)]             [7인 에이전트 오케스트라 (book-writer)]            [기계적 게이트 & 배포]
──────────────────                 ──────────────────────────────────          ────────────────────────────────────────          ──────────────────────
book-outline.md             ──┐    docs/toc.json (3부 8장·32절 슬러그)         Tier 1: CLAUDE.md + .claude/agents/*.md           scripts/crosscheck.py
toc-wikidocs.json           ──┼─▶  docs/verified-facts.md               ──▶    Tier 2: SKILL.md (모드 라우터: writing)    ──▶    scripts/verify.py
citation_verification_      ──┘      (18개 검증 DOI + 산재통계/법령)           Tier 3: workflows/01-writing.md (Lazy Load)         - 메타데이터/분량/AST
  receipt.json                     references/style-guide/presets.md              │                                                - 가짜 인용·금지어 0건
02-WIKIDOCS-FORMAT.md       ────▶    (industrial-safety + WikiDocs 템플릿)        ▼  (SendMessage P2P 직접 소통)                   - 스킬 안티패턴 감사
                                                                               researcher(Opus) ➔ chapter-writer(Opus)             │
                                                                                 ➔ [fact|tech|structure] 병렬(Read-Only)           ▼
                                                                                 ➔ proofreader(Sonnet) ➔ chapter-reviewer(Opus)   TOC.md + pages/*.md
                                                                                                                                   ➔ git push (WikiDocs 자동 반영)
```

---

## 2. 입력 구조 설계 (파일 입력 · 컨텍스트 주입 · 프롬프트 매핑)

| 연동 계층 | 입력 소스 (이번 과제 산출물) | 하네스 매핑 대상 (중간과제 구축) | 입력 방식 및 역할 (Why-First) |
| :--- | :--- | :--- | :--- |
| **① 구조 입력 (File Input)** | [`book-outline.md`](book-outline.md)<br/>[`wikidocs-smart-safety/toc-wikidocs.json`](wikidocs-smart-safety/toc-wikidocs.json) | `docs/toc.json` | 3부 8장(32개 소목차)의 챕터 슬러그(`chapter-01`~`08`), 핵심 주장, 공식 링크를 JSON 단일 진실 공급원으로 동기화하여 `status.py`·`verify.py`가 진척률과 링크 정합성을 기계적으로 추적한다. |
| **② 사실·인용 입력 (Fact SoT)** | [`citation_verification_receipt.json`](wikidocs-smart-safety/citation_verification_receipt.json)<br/>(Crossref 검증 DOI 18편 + 10대 공식 자료) | `docs/verified-facts.md` | 검증 완료된 18편의 DOI와 2024년 고용노동부 통계(589명)·포스코/현대건설/CJ대한통운 팩트를 레지스트리에 등재한다. `chapter-writer`는 웹 검색이 차단되어 있으므로 이 레지스트리와 리서치 노트만 참조해 **가짜 인용(Hallucination) 0%**를 강제한다. |
| **③ 포맷·문체 입력 (Layer 3 Context)** | [`02-WIKIDOCS-FORMAT-AND-TEMPLATES.md`](wikidocs-smart-safety/02-WIKIDOCS-FORMAT-AND-TEMPLATES.md) | `.claude/skills/book-writer/references/style-guide/presets.md` | 위키독스 계층형 템플릿(`학습 목표 → 핵심 주장 → 실증 사례 박스 → 체크리스트 → 참고문헌`)을 Layer 3 참조 레이어에 주입하여 메인 `SKILL.md` 비대화(안티패턴 1)를 막고 컨텍스트 예산을 보호한다. |
| **④ 실행 프롬프트 (Orchestrator Trigger)** | [`decision-log.md`](decision-log.md)의 장별 경계 규약 | `/write-chapter chapter-0X` (`workflows/01-writing.md`) | 오케스트레이터에 ***"`book-outline.md`의 제X장 핵심 주장과 `decision-log.md`의 장 간 경계 규약에 따라 위키독스 표준 계층형(0X 및 0X-1~4)으로 집필하라"***는 타깃 프롬프트만 전달하고, 세부 원고·피드백은 `SendMessage` P2P로 직송한다. |

---

## 3. 에이전트별 입력 소비 및 기계적 검증 루프

1. **`researcher` (Opus)** ➔ `book-outline.md` 제X장의 검증 DOI 3~4편과 기업 실증 사례를 심층 확장해 `research/chapter-0X-notes.md` 작성 후 `chapter-writer`에게 `SendMessage` 직송.
2. **`chapter-writer` (Opus)** ➔ 리서치 노트와 위키독스 템플릿을 결합해 대목차(`0X`) 및 소목차(`0X-1`~`0X-4`) 초고를 작성하고 3인 병렬 검토단에 P2P 검토 요청.
3. **읽기 전용 5인 방어선 (`fact-checker` · `tech-reviewer` · `structure-reviewer` · `proofreader` · `chapter-reviewer`)** ➔ `docs/verified-facts.md` 대조, 아키텍처·코드 무결성, `decision-log.md` 중복 방지 준수, 한국어 AI 티 제거 윤문을 거쳐 `status: approved` 도장 부여.
4. **기계적 게이트 및 WikiDocs 자동 배포** ➔ `python scripts/crosscheck.py chapter-0X` 및 `python scripts/verify.py` 통과 후 승인된 대목차·소목차 마크다운을 루트 [`TOC.md`](TOC.md)와 [`pages/`](pages/) 디렉토리에 반영하고 `git push`하면 **WikiDocs에 자동 동기화**된다.
