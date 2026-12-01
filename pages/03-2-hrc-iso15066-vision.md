# 03-2. 인간-로봇 협업(HRC) 안전 아키텍처: ISO/TS 15066과 비전·LiDAR 동적 제어

> **📌 한 줄 요약**: Scholz et al.(2025)·Robinson et al.(2023)·Giallanza et al.(2024)을 기반으로 비전·LiDAR 기반 동적 속도·이격 제어(SSM)를 해설합니다.

---

## 1. 현장 문제 제기 (Why-First)

Scholz et al.(2025)·Robinson et al.(2023)·Giallanza et al.(2024)을 기반으로 비전·LiDAR 기반 동적 속도·이격 제어(SSM)를 해설합니다. 기존 사후 처방식 서류 관리와 분절된 단독 안전장비(사일로) 환경에서는 위험 징후가 실시간 조치로 이어지지 못해 동일한 유형의 중대재해가 반복됩니다.

## 2. 핵심 아키텍처 및 분석 관점

* **소속 장 핵심 주장**: 물리적 안전펜스가 제거된 스마트 팩토리의 인간-로봇 협업(HRC)과 고위험 제철·화학 밀폐공간에서는 ISO/TS 15066 기반 속도·이격거리 모니터링(SSM) 비전·LiDAR 센서 융합과 투척형 복합가스 IoT의 관제 플랫폼 연동을 결합해야 생산성 저하 없이 끼임·질식 중대재해를 근원 차단할 수 있다.
* **설계 초점**: 본 절은 `book-outline.md` 및 `decision-log.md`의 장별 경계 규약에 따라 타 장과의 중복을 배제하고, 해당 절 고유의 기술·법규·운영 트레이드오프를 검증된 1차 근거와 함께 전개합니다.

| 비교 항목 | 기존 사일로(Silo) 방식 | 통합 스마트 안전플랫폼 방식 |
| :--- | :--- | :--- |
| **위험 감지** | 단독 센서·육안 순찰 의존 | AI 비전·IoT·위치 데이터 멀티모달 융합 |
| **대응 속도** | 구두 보고·사후 조치 (지연) | 엣지 실시간 경보 및 설비 인터록(Interlock) |
| **법적 증빙** | 서류·엑셀 수기 기록 | 타임스탬프 기반 위변조 방지 Audit Trail |

## 3. 🏭 실증 사례 및 근거 연결

> **연계 사례**: **포스코(POSCO) '스마트 세이프티 볼(Smart Safety Ball)' 제철소 밀폐공간 관제**  
> 직경 60mm·무게 100g 오뚝이 구조의 투척형 복합가스 감지기 — 산소(O2)·일산화탄소(CO)·황화수소(H2S) 농도를 작업 전 사전 측정해 BLE로 작업자·동료·관제센터에 자동 경보 전파

## 4. 📚 본 절의 검증된 주요 근거

1. Scholz, C., et al. (2025). Sensor-Enabled Safety Systems for Human–Robot Collaboration: A Review. *IEEE Sensors Journal*. https://doi.org/10.1109/JSEN.2024.3496905
2. Giallanza, A., et al. (2024). Occupational health and safety issues in human-robot collaboration: State of the art and open challenges. *Safety Science*, 169, 106313. https://doi.org/10.1016/j.ssci.2023.106313
3. Robinson, N., Tidd, B., Campbell, D., Kulić, D., & Corke, P. (2023). Robotic Vision for Human-Robot Interaction and Collaboration: A Survey and Systematic Review. *ACM Transactions on Human-Robot Interaction*, 12(1), 1–66. https://doi.org/10.1145/3570731
4. 포스코(POSCO) 기술자료 — 밀폐공간 유해가스 감지 장치 '스마트 세이프티 볼(Smart Safety Ball)' 개발 및 제철소·그룹사 확산 사례. https://www.posco.com/

---

> **➡️ 다음 페이지 안내**: 다음 [03-3. [혁신 사례] 포스코 '스마트 세이프티 볼'과 제철소 밀폐공간 통합 관제](03-3-posco-smart-safety-ball.md) 페이지에서 이어서 살펴봅니다.
