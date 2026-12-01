# 02. 통합 스마트 안전플랫폼의 핵심 아키텍처와 기술 스택

> **소속**: 제1부. 서론과 통합 스마트 안전플랫폼의 핵심 기술

> **🎯 이 장에서 배우는 것 (학습 목표)**
> - 감지(Edge) · 연결(Network) · 관제/제어(Platform)로 구성된 3계층 통합 안전플랫폼 참조 아키텍처를 설계합니다.
> - 유해가스·분진·온습도·자세·위치를 융합하는 멀티모달 스마트 PPE 웨어러블 센서 노드의 공학적 설계 기준을 파악합니다.
> - BLE·UWB·LiDAR 측위 기술의 트레이드오프와 인간 중심 디지털 트윈 기반 실시간 설비 인터록(Interlock) 원리를 이해합니다.

---

## 💡 이 장의 핵심 주장 (Core Claim)

> **"예측적 통합 안전플랫폼은 단순 대시보드 UI가 아니라 ① 엣지·웨어러블 감지 계층 → ② 초저지연 통신·엣지 AI 추론 계층 → ③ 인간 중심 디지털 트윈 및 실시간 설비 인터록(Interlock) 제어 계층의 3계층 아키텍처로 설계되어야 현장 지연(Latency) 없이 사고 직전 개입이 가능하다."**

협착·추락·유독가스 누출처럼 수백 밀리초(ms) 내 즉각 개입이 필요한 산업현장에서 클라우드 단독 처리의 지연 한계를 짚고, 엣지-클라우드 하이브리드 3계층 참조 아키텍처를 정의한다. 멀티모달 스마트 PPE 센서 노드, BLE·UWB·LiDAR 정밀 측위 트레이드오프, 인간 중심 디지털 트윈(Human-Focused Digital Twin)과 설비 인터록 연동 원리를 체계화한다.

---

## 🗺️ 이 장의 구성 (소목차 로드맵)

| 절 | 소목차 페이지 | 다루는 핵심 내용 |
| :--- | :--- | :--- |
| **02-1** | [02-1. 3계층 통합 안전플랫폼 참조 아키텍처 (Edge · Network · Platform)](02-1-three-tier-architecture.md) | 현장 센서부터 엣지 게이트웨이, 중앙 관제, 설비 PLC 인터록까지 데이터가 흐르는 3계층 표준 구조와 지연시간 요구사항을 정의합니다. |
| **02-2** | [02-2. 스마트 PPE와 멀티모달 웨어러블 센서 노드: 가스·분진·생체·위치 융합](02-2-smart-ppe-wearables.md) | Formisano et al.(2024)의 멀티센서 노드 구조를 바탕으로 유해가스·분진·자세·위치 데이터를 통합할 때의 전력·착용성 설계를 해설합니다. |
| **02-3** | [02-3. 엣지 AI 컴퓨터 비전과 실내외 정밀 측위(BLE · UWB · LiDAR) 트레이드오프](02-3-edge-ai-localization.md) | 분진·역광·금속 반사가 심한 산업현장에서 비전, BLE, UWB, LiDAR의 정밀도·비용·인프라 구축 난이도를 비교합니다. |
| **02-4** | [02-4. 인간 중심 디지털 트윈(Human-Focused Digital Twin)과 실시간 설비 인터록](02-4-human-digital-twin.md) | Park et al.(2023)의 인간 중심 디지털 트윈 프레임워크를 적용해 작업자 행동을 가상 시뮬레이션하고 물리 설비 정지로 연결하는 구조를 설명합니다. |

---

## 🏭 대표 실증 사례 박스: 멀티모달 웨어러블 안전 센서 노드 모의현장 실증 (Formisano et al., 2024)

> 유해가스(O2/CO/CO2/VOC)·미세먼지(PM)·온습도·위치·음향·자세 센서를 초소형 웨어러블 노드로 통합하여 전력·착용성·실시간 경보 지연시간의 균형을 실증

---

## ✅ 이 장의 실무 점검 체크리스트

- [ ] 긴급 정지(Interlock)가 필요한 공정에서 클라우드 왕복 지연 없이 엣지 단에서 수백 ms 내 경보·제어가 작동하는가?
- [ ] 현장 조명·분진·금속 반사 환경을 고려하여 AI 비전·BLE·UWB·LiDAR 중 적합한 센서 퓨전 조합을 선정했는가?
- [ ] 작업자 위치·생체·환경 데이터가 단일 대시보드뿐 아니라 디지털 트윈과 설비 제어 로직에 양방향 연동되는가?

---

## 📚 검증된 참고문헌 (Verified References)

1. Park, J., Lee, D., Jimenez, J. A., Lee, S., & Kim, J. (2023). Human-Focused Digital Twin Applications for Occupational Safety and Health in Workplaces: A Brief Survey and Research Directions. *Applied Sciences*, 13(7), 4598. https://doi.org/10.3390/app13074598
2. Formisano, F., Dellutri, M., Massera, E., Del Giudice, A., Barretta, L., & Di Francia, G. (2024). Wearable Sensor Node for Safety Improvement in Workplaces: Technology Assessment in a Simulated Environment. *Sensors*, 24(15), 4993. https://doi.org/10.3390/s24154993
3. ISO 45001:2018 (Occupational health and safety management systems) & 안전보건공단(KOSHA) 스마트 안전장비 기술기준. https://www.kosha.or.kr/
