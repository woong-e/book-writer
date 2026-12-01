# 02-4. 인간 중심 디지털 트윈(Human-Focused Digital Twin)과 실시간 설비 인터록

> **📌 한 줄 요약**: Park et al.(2023)의 인간 중심 디지털 트윈 프레임워크를 적용해 작업자 행동을 가상 시뮬레이션하고 물리 설비 정지로 연결하는 구조를 설명합니다.

---

## 1. 현장 문제 제기 (Why-First)

Park et al.(2023)의 인간 중심 디지털 트윈 프레임워크를 적용해 작업자 행동을 가상 시뮬레이션하고 물리 설비 정지로 연결하는 구조를 설명합니다. 기존 사후 처방식 서류 관리와 분절된 단독 안전장비(사일로) 환경에서는 위험 징후가 실시간 조치로 이어지지 못해 동일한 유형의 중대재해가 반복됩니다.

## 2. 핵심 아키텍처 및 분석 관점

* **소속 장 핵심 주장**: 예측적 통합 안전플랫폼은 단순 대시보드 UI가 아니라 ① 엣지·웨어러블 감지 계층 → ② 초저지연 통신·엣지 AI 추론 계층 → ③ 인간 중심 디지털 트윈 및 실시간 설비 인터록(Interlock) 제어 계층의 3계층 아키텍처로 설계되어야 현장 지연(Latency) 없이 사고 직전 개입이 가능하다.
* **설계 초점**: 본 절은 `book-outline.md` 및 `decision-log.md`의 장별 경계 규약에 따라 타 장과의 중복을 배제하고, 해당 절 고유의 기술·법규·운영 트레이드오프를 검증된 1차 근거와 함께 전개합니다.

| 비교 항목 | 기존 사일로(Silo) 방식 | 통합 스마트 안전플랫폼 방식 |
| :--- | :--- | :--- |
| **위험 감지** | 단독 센서·육안 순찰 의존 | AI 비전·IoT·위치 데이터 멀티모달 융합 |
| **대응 속도** | 구두 보고·사후 조치 (지연) | 엣지 실시간 경보 및 설비 인터록(Interlock) |
| **법적 증빙** | 서류·엑셀 수기 기록 | 타임스탬프 기반 위변조 방지 Audit Trail |

## 3. 🏭 실증 사례 및 근거 연결

> **연계 사례**: **멀티모달 웨어러블 안전 센서 노드 모의현장 실증 (Formisano et al., 2024)**  
> 유해가스(O2/CO/CO2/VOC)·미세먼지(PM)·온습도·위치·음향·자세 센서를 초소형 웨어러블 노드로 통합하여 전력·착용성·실시간 경보 지연시간의 균형을 실증

## 4. 📚 본 절의 검증된 주요 근거

1. Park, J., Lee, D., Jimenez, J. A., Lee, S., & Kim, J. (2023). Human-Focused Digital Twin Applications for Occupational Safety and Health in Workplaces: A Brief Survey and Research Directions. *Applied Sciences*, 13(7), 4598. https://doi.org/10.3390/app13074598
2. Formisano, F., Dellutri, M., Massera, E., Del Giudice, A., Barretta, L., & Di Francia, G. (2024). Wearable Sensor Node for Safety Improvement in Workplaces: Technology Assessment in a Simulated Environment. *Sensors*, 24(15), 4993. https://doi.org/10.3390/s24154993
3. ISO 45001:2018 (Occupational health and safety management systems) & 안전보건공단(KOSHA) 스마트 안전장비 기술기준. https://www.kosha.or.kr/

---

> **➡️ 다음 페이지 안내**: 이것으로 제02장을 마칩니다. 다음 [03. [제조] 스마트 팩토리의 자율 안전관제: 협동로봇·위험설비·밀폐공간 혁신 사례](03-manufacturing-case.md)에서 논의를 확장합니다.
