# 08-2. LLM·RAG 기반 위험성평가(KRAS) 자동화와 에이전틱 안전관제(Agentic EHS)

> **📌 한 줄 요약**: Oral et al.(2026)과 Speiser et al.(2025)의 연구를 바탕으로 KOSHA 지침과 과거 아차사고 DB를 결합한 에이전틱 위험성평가 구조를 설계합니다.

---

## 1. 현장 문제 제기 (Why-First)

Oral et al.(2026)과 Speiser et al.(2025)의 연구를 바탕으로 KOSHA 지침과 과거 아차사고 DB를 결합한 에이전틱 위험성평가 구조를 설계합니다. 기존 사후 처방식 서류 관리와 분절된 단독 안전장비(사일로) 환경에서는 위험 징후가 실시간 조치로 이어지지 못해 동일한 유형의 중대재해가 반복됩니다.

## 2. 핵심 아키텍처 및 분석 관점

* **소속 장 핵심 주장**: 단일 객체 탐지(예: 안전모 미착용)에 머무른 1세대 AI CCTV를 넘어, 차세대 통합 안전플랫폼은 문맥 인식 대규모 비전-언어 모델(LVLM), 법령·KOSHA 지침 근거 기반 RAG+에이전틱 안전관제(Agentic EHS), 그리고 환각 방지 결정론적 게이트와 인간 중심(Human-in-the-Loop) 거버넌스가 결합된 자율 예방 생태계로 진화한다.
* **설계 초점**: 본 절은 `book-outline.md` 및 `decision-log.md`의 장별 경계 규약에 따라 타 장과의 중복을 배제하고, 해당 절 고유의 기술·법규·운영 트레이드오프를 검증된 1차 근거와 함께 전개합니다.

| 비교 항목 | 기존 사일로(Silo) 방식 | 통합 스마트 안전플랫폼 방식 |
| :--- | :--- | :--- |
| **위험 감지** | 단독 센서·육안 순찰 의존 | AI 비전·IoT·위치 데이터 멀티모달 융합 |
| **대응 속도** | 구두 보고·사후 조치 (지연) | 엣지 실시간 경보 및 설비 인터록(Interlock) |
| **법적 증빙** | 서류·엑셀 수기 기록 | 타임스탬프 기반 위변조 방지 Audit Trail |

## 3. 🏭 실증 사례 및 근거 연결

> **연계 사례**: **LVLM 문맥 인식 안전평가(Kim et al., 2025) & RAG+Agentic AI 위험성평가(Speiser et al., 2025)**  
> 도메인 LoRA 파인튜닝 LVLM의 복합 현장 위험 추론과 안전 기준 지식베이스(RAG)+멀티 에이전트 기반 위험성평가 자동화·검증 파이프라인

## 4. 📚 본 절의 검증된 주요 근거

1. Kim, T., et al. (2025). Optimizing large vision-language models for context-aware construction safety assessment. *Automation in Construction*, 179, 106510. https://doi.org/10.1016/j.autcon.2025.106510
2. Oral, M., et al. (2026). Usability of large language models for building construction safety risk assessment. *Engineering, Construction and Architectural Management*. https://doi.org/10.1108/ECAM-08-2024-1143
3. Speiser, K., et al. (2025). Risk Assessment for Construction Safety with Retrieval-Augmented Generation and Agentic Artificial Intelligence. *Lecture Notes in Civil Engineering* (Springer). https://doi.org/10.1007/978-981-96-8769-5_29

---

> **➡️ 다음 페이지 안내**: 다음 [08-3. 생성형 AI 안전관제의 환각 방지 가드레일과 Human-in-the-Loop 검증 체계](08-3-hallucination-guardrails.md) 페이지에서 이어서 살펴봅니다.
