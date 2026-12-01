# 03. [제조] 스마트 팩토리의 자율 안전관제: 협동로봇·위험설비·밀폐공간 혁신 사례

> **소속**: 제2부. 제조·건설·물류 3대 산업 통합 안전플랫폼 심층 혁신 사례

> **🎯 이 장에서 배우는 것 (학습 목표)**
> - 제조업 핵심 중대재해(끼임·협착·밀폐공간 질식·화재 폭발)의 발생 구조와 기존 고정식 방호장치의 한계를 이해합니다.
> - ISO/TS 15066 표준 기반 인간-로봇 협업(HRC)의 속도·이격 모니터링(SSM) 및 로봇 비전·LiDAR 융합 기술을 분석합니다.
> - 포스코 '스마트 세이프티 볼'의 밀폐공간 복합가스 실시간 경보·관제 사례와 OT-IT 페일세이프 연동 원칙을 습득합니다.

---

## 💡 이 장의 핵심 주장 (Core Claim)

> **"물리적 안전펜스가 제거된 스마트 팩토리의 인간-로봇 협업(HRC)과 고위험 제철·화학 밀폐공간에서는 ISO/TS 15066 기반 속도·이격거리 모니터링(SSM) 비전·LiDAR 센서 융합과 투척형 복합가스 IoT의 관제 플랫폼 연동을 결합해야 생산성 저하 없이 끼임·질식 중대재해를 근원 차단할 수 있다."**

2024년 175명의 사고사망이 발생한 제조업의 끼임·협착·밀폐공간 질식·화재 폭발 프로파일을 분석한다. 협동로봇 환경에서 ISO/TS 15066 기반 비전·LiDAR 동적 안전구역 제어 원리를 규명하고, 포스코의 '스마트 세이프티 볼' 밀폐공간 통합 관제 사례 및 OT(Safety PLC)-IT(안전 관제) 결합 교훈을 도출한다.

---

## 🗺️ 이 장의 구성 (소목차 로드맵)

| 절 | 소목차 페이지 | 다루는 핵심 내용 |
| :--- | :--- | :--- |
| **03-1** | [03-1. 제조업 중대재해 프로파일: 끼임·협착·유해가스 질식·화재 폭발](03-1-manufacturing-hazard-profile.md) | 2024년 제조업 사고사망 175명 현황을 바탕으로 컨베이어·프레스 끼임, 밀폐공간 질식, 화학공정 화재의 구조적 원인을 정리합니다. |
| **03-2** | [03-2. 인간-로봇 협업(HRC) 안전 아키텍처: ISO/TS 15066과 비전·LiDAR 동적 제어](03-2-hrc-iso15066-vision.md) | Scholz et al.(2025)·Robinson et al.(2023)·Giallanza et al.(2024)을 기반으로 비전·LiDAR 기반 동적 속도·이격 제어(SSM)를 해설합니다. |
| **03-3** | [03-3. [혁신 사례] 포스코 '스마트 세이프티 볼'과 제철소 밀폐공간 통합 관제](03-3-posco-smart-safety-ball.md) | 포스코 제철소와 그룹사 현장에 확산된 투척형 복합가스 감지기의 하드웨어 설계와 BLE 기반 실시간 경보 연동 아키텍처를 해부합니다. |
| **03-4** | [03-4. 제조 통합 플랫폼 설계 교훈: OT(PLC/인터록)와 IT(안전 관제)의 결합](03-4-ot-it-interlock-lessons.md) | 오경보로 인한 라인 가동률 저하를 막는 다중 센서 교차 검증과 Safety PLC 기반 페일세이프(Fail-Safe) 통합 설계 원칙을 제시합니다. |

---

## 🏭 대표 실증 사례 박스: 포스코(POSCO) '스마트 세이프티 볼(Smart Safety Ball)' 제철소 밀폐공간 관제

> 직경 60mm·무게 100g 오뚝이 구조의 투척형 복합가스 감지기 — 산소(O2)·일산화탄소(CO)·황화수소(H2S) 농도를 작업 전 사전 측정해 BLE로 작업자·동료·관제센터에 자동 경보 전파

---

## ✅ 이 장의 실무 점검 체크리스트

- [ ] 협동로봇(HRC) 작업 공간에 작업자 접근 거리별 동적 감속·정지(SSM) 로직이 ISO/TS 15066 기준으로 검증되었는가?
- [ ] 밀폐공간 진입 전 작업자가 직접 들어가지 않고 유해가스(O2/CO/H2S)를 사전 측정·관제 연동할 수 있는가?
- [ ] AI 비전 오경보로 인한 불필요한 생산라인 비상정지를 줄이기 위해 다중 센서 교차 검증과 Safety PLC를 연동했는가?

---

## 📚 검증된 참고문헌 (Verified References)

1. Scholz, C., et al. (2025). Sensor-Enabled Safety Systems for Human–Robot Collaboration: A Review. *IEEE Sensors Journal*. https://doi.org/10.1109/JSEN.2024.3496905
2. Giallanza, A., et al. (2024). Occupational health and safety issues in human-robot collaboration: State of the art and open challenges. *Safety Science*, 169, 106313. https://doi.org/10.1016/j.ssci.2023.106313
3. Robinson, N., Tidd, B., Campbell, D., Kulić, D., & Corke, P. (2023). Robotic Vision for Human-Robot Interaction and Collaboration: A Survey and Systematic Review. *ACM Transactions on Human-Robot Interaction*, 12(1), 1–66. https://doi.org/10.1145/3570731
4. 포스코(POSCO) 기술자료 — 밀폐공간 유해가스 감지 장치 '스마트 세이프티 볼(Smart Safety Ball)' 개발 및 제철소·그룹사 확산 사례. https://www.posco.com/
