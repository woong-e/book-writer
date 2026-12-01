# 📘 최종 책 설계서 (`book-outline.md`)

> **설계 방법론**: [`Imbad0202/academic-research-skills`](https://github.com/Imbad0202/academic-research-skills) (`/ars-plan` 소크라테스식 설계 · `/ars-citation-check` Crossref REST API DOI 18/18 실시간 검증 · `Integrity Review Protocol` Stage 4.5 통과)  
> **출판 플랫폼**: **위키독스(WikiDocs)** 표준 계층형 (`Chapter` 대목차 허브 ➔ `Section` 소목차 개별 페이지 분리, 상세 템플릿: [`wikidocs-smart-safety/02-WIKIDOCS-FORMAT-AND-TEMPLATES.md`](wikidocs-smart-safety/02-WIKIDOCS-FORMAT-AND-TEMPLATES.md))  
> **인용 검증 영수증**: [`wikidocs-smart-safety/citation_verification_receipt.json`](wikidocs-smart-safety/citation_verification_receipt.json) (**학술 DOI 18/18 PASS · 가짜 인용 0건**)

---

## 1. 책 기본 정보 (제목 · 타겟 독자 · 집필 목적)

- **책 제목**: 《스마트 안전의 최전선: 제조·건설·물류 분야 통합 안전플랫폼 혁신 사례》
- **타겟 독자**: 현장 안전보건관리책임자·EHS 실무자, 스마트팩토리·스마트건설·스마트물류 플랫폼 기획자 및 개발자, 산업안전·디지털 전환(DX) 융합 전공 대학(원)생 *(안전공학·법규 25% + 통합 플랫폼 아키텍처 30% + 3대 산업 실증 사례 45%의 균형형 구성)*
- **집필 목적**: 중대재해처벌법 시대의 형식적 서류 관리와 분절된 단독 CCTV·센서(사일로)의 구조적 한계를 진단하고, **제조·건설·물류 3대 고위험 산업에서 AI·IoT·디지털 트윈·컴퓨터 비전을 하나의 데이터 파이프라인과 설비 제어(Interlock)로 통합한 '예측적 통합 안전플랫폼'의 아키텍처·실증 사례·도입 전략·법적 거버넌스**를 검증된 학술·공식 근거와 함께 위키독스 연재형 실무 설계서로 제시한다.

---

## 2. 장(Chapter) 및 절(Section)별 상세 목차, 핵심 요약 및 검증 완료 레퍼런스

### 📦 제1부. 서론과 통합 스마트 안전플랫폼의 핵심 기술 (1~2장)

---

#### 제1장. 산업안전 패러다임의 대전환: 사일로형 사후 대응에서 예측적 통합 안전플랫폼으로 (`WikiDocs: 01`)

> **장 요약 (4줄)**  
> 고용노동부의 2024년 재해조사 대상 사고사망 통계(589명)를 출발점으로 건설업(276명)·제조업(175명)·기타(운수·창고 등 138명)에 중대재해가 고착화된 구조적 원인을 분석한다. 현장에 개별 CCTV나 가스 감지기가 보급되었음에도 사고가 반복되는 핵심 이유는 장비 부재가 아니라 **사후 처방식 서류 관리와 데이터 단절(사일로 운영)**임을 논증한다. 나아가 Industry 4.0의 자동화가 동반하는 새로운 인간-기계 상호작용 위험을 통제하기 위해 왜 **예측적 통합 안전플랫폼**으로의 전환이 필수적인지 밝히고, 책 전체를 관통하는 3대 산업(제조·건설·물류) 위험 물리학 비교 프레임워크를 수립한다.

- **핵심 주장**: 사후 대응과 분절형 단독 센서(사일로)의 한계를 넘어, AI·IoT·디지털 트윈 데이터를 실시간 관제와 작업 제어로 묶는 '예측적 통합 안전플랫폼'으로 전환해야 중대재해를 구조적으로 줄일 수 있다.
- **절(Section)별 상세 목차 및 요약**:
  - **`01-1.` 숫자로 보는 대한민국 산업재해의 구조적 고착화 (제조·건설·물류 3대 고위험군)**: 2024년 사고사망자 589명 중 추락(227명·38.5%)·끼임·부딪힘이 집중되는 3대 산업군과 50인 미만 사업장(339명·57.6%)의 취약 구조를 데이터로 해부한다.
  - **`01-2.` 서류 중심 안전관리와 사일로(Silo)형 단독 장비가 실패하는 3가지 메커니즘**: 형식적 위험성평가, 단독 경보기의 경보 피로(Alarm Fatigue), 무전기·메신저 구두 보고 휘발이 제임스 리즌의 스위스 치즈 모델 방어선에 구멍을 내는 과정을 설명한다.
  - **`01-3.` Industry 4.0의 역설: 자동화가 만든 새로운 위험과 예측적 통합 플랫폼의 필연성**: 자동화 설비·로봇 도입이 기존 위험을 줄이는 동시에 새로운 인지적·물리적 위험을 낳는 역설을 학술 문헌으로 분석하고 선제적 통합 관제의 필요성을 도출한다.
  - **`01-4.` 이 책의 통합 분석 프레임워크: 3대 산업의 위험 물리학 비교**: 제조(고정밀·로봇/가스), 건설(비정형·동적 추락/붕괴), 물류(고밀도·이동체 충돌)의 위험 특성을 공통 플랫폼 레이어 위에서 비교하는 분석 틀을 제시한다.
- **검증 완료 레퍼런스 (3건)**:
  1. `[공식 통계]` 고용노동부 (2025). 『2024년 산업재해 현황 부가통계: 재해조사 대상 사고사망 발생 현황 잠정결과』. https://www.moel.go.kr/
  2. `[Crossref VERIFIED]` Badri, A., Boudreau-Trudel, B., & Souissi, A. S. (2018). Occupational health and safety in the industry 4.0 era: A cause for major concern? *Safety Science*, 109, 403–411. https://doi.org/10.1016/j.ssci.2018.06.012
  3. `[Crossref VERIFIED]` Zorzenon, R., Lizarelli, F. L., & De Moura, D. A. (2022). What is the potential impact of industry 4.0 on health and safety at work? *Safety Science*, 153, 105802. https://doi.org/10.1016/j.ssci.2022.105802

---

#### 제2장. 통합 스마트 안전플랫폼의 핵심 아키텍처와 기술 스택 (`WikiDocs: 02`)

> **장 요약 (4줄)**  
> 예측적 통합 안전플랫폼을 단순한 모니터링 대시보드가 아닌 **① 엣지·웨어러블 감지 계층 → ② 초저지연 통신·엣지 AI 추론 계층 → ③ 인간 중심 디지털 트윈 및 실시간 설비 인터록(Interlock) 제어 계층**의 3계층 참조 아키텍처로 정식화한다. 협착·추락·유독가스 누출처럼 수백 밀리초(ms) 내 즉각 개입이 필요한 현장에서는 클라우드 단독 처리가 치명적 지연(Latency)을 초래하므로 엣지-클라우드 하이브리드 구조가 필수임을 논증한다. 스마트 PPE 멀티센서 노드, BLE·UWB·LiDAR 정밀 측위의 공학적 트레이드오프, 그리고 인간 중심 디지털 트윈의 동기화 원리를 체계적으로 정리한다.

- **핵심 주장**: 통합 안전플랫폼은 엣지 감지, 초저지연 통신·추론, 인간 중심 디지털 트윈 및 실시간 설비 인터록의 3계층 아키텍처로 설계되어야 현장 지연 없이 사고 직전 개입이 가능하다.
- **절(Section)별 상세 목차 및 요약**:
  - **`02-1.` 3계층 통합 안전플랫폼 참조 아키텍처 (Edge · Network · Platform)**: 현장 센서부터 관제 센터·설비 PLC 인터록까지 데이터가 흐르는 3계층 표준 파이프라인과 지연시간(Latency) 요구사항을 정의한다.
  - **`02-2.` 스마트 PPE와 멀티모달 웨어러블 센서 노드: 유해가스·분진·생체·위치 융합**: 산소·일산화탄소·VOC·미세먼지·온습도·IMU 자세 센서를 초소형 웨어러블 노드로 통합할 때의 전력·착용성·정확도 설계 기준을 다룬다.
  - **`02-3.` 엣지 AI 컴퓨터 비전과 실내외 정밀 측위(BLE · UWB · LiDAR) 트레이드오프**: 산업현장의 조명·분진·금속 반사 환경에서 카메라 비전, BLE, UWB, LiDAR의 측위 오차와 비용·배터리 트레이드오프를 비교한다.
  - **`02-4.` 인간 중심 디지털 트윈(Human-Focused Digital Twin)과 실시간 설비 인터록**: 작업자 생체·위치·행동 데이터를 가상공간에 실시간 매핑하여 위험을 사전 시뮬레이션하고 물리 설비 정지(Interlock)로 연결하는 구조를 설명한다.
- **검증 완료 레퍼런스 (3건)**:
  1. `[Crossref VERIFIED]` Park, J., Lee, D., Jimenez, J. A., Lee, S., & Kim, J. (2023). Human-Focused Digital Twin Applications for Occupational Safety and Health in Workplaces: A Brief Survey and Research Directions. *Applied Sciences*, 13(7), 4598. https://doi.org/10.3390/app13074598
  2. `[Crossref VERIFIED]` Formisano, F., Dellutri, M., Massera, E., Del Giudice, A., Barretta, L., & Di Francia, G. (2024). Wearable Sensor Node for Safety Improvement in Workplaces: Technology Assessment in a Simulated Environment. *Sensors*, 24(15), 4993. https://doi.org/10.3390/s24154993
  3. `[국제 표준 · 기술 기준]` ISO 45001:2018 (Occupational health and safety management systems) & 안전보건공단(KOSHA) 스마트 안전장비 기술기준. https://www.kosha.or.kr/

---

### 🏭 제2부. 제조·건설·물류 3대 산업 통합 안전플랫폼 심층 혁신 사례 (3~5장)

---

#### 제3장. [제조] 스마트 팩토리의 자율 안전관제: 협동로봇·위험설비·밀폐공간 혁신 사례 (`WikiDocs: 03`)

> **장 요약 (4줄)**  
> 물리적 안전펜스가 제거된 스마트 팩토리의 인간-로봇 협업(HRC) 라인과 고위험 제철·화학 밀폐공간에서 발생하는 끼임·협착·유해가스 질식 재해의 메커니즘을 심층 분석한다. ISO/TS 15066 국제 표준에 따른 속도·이격거리 모니터링(SSM)을 스테레오 비전·LiDAR 센서 퓨전으로 구현하여 생산성 저하(불필요한 비상정지) 없이 작업자를 보호하는 동적 안전구역 제어 원리를 규명한다. 실증 사례로 포스코의 투척형 복합가스 감지기 '스마트 세이프티 볼'과 제철소 밀폐공간 통합 관제 연동 사례를 해부하고, OT(PLC 인터록)와 IT(안전 플랫폼) 결합 시의 실무 설계 교훈을 도출한다.

- **핵심 주장**: 펜스 없는 인간-로봇 협업(HRC)과 제철·화학 밀폐공간에서는 ISO/TS 15066 기반 비전·LiDAR 동적 제어와 투척형 복합가스 IoT의 관제 연동이 생산성 저하 없이 끼임·질식 재해를 근원 차단한다.
- **절(Section)별 상세 목차 및 요약**:
  - **`03-1.` 제조업 중대재해 프로파일: 끼임·협착·유해가스 질식·화재 폭발의 구조**: 2024년 제조업 사고사망 175명 사례를 중심으로 컨베이어·프레스 끼임, 밀폐공간 질식, 화학공정 화재의 현장 위험 패턴을 정리한다.
  - **`03-2.` 인간-로봇 협업(HRC) 안전 아키텍처: ISO/TS 15066과 비전·LiDAR 동적 제어**: 작업자 접근 거리에 따라 로봇 속도를 동적으로 감속·정지시키는 SSM(Speed and Separation Monitoring)과 로봇 비전 기반 안전 인식 기술을 해설한다.
  - **`03-3.` [혁신 사례] 포스코 '스마트 세이프티 볼'과 제철소 밀폐공간 통합 관제**: 직경 60mm·무게 100g 오뚝이 구조로 밀폐공간에 사전 투척해 $O_2$/$CO$/$H_2S$ 3대 가스를 BLE로 실시간 측정·경보하는 포스코 사례와 그룹사 확산 성과를 분석한다.
  - **`03-4.` 제조 통합 플랫폼 설계 교훈: OT(PLC/인터록)와 IT(안전 관제)의 결합**: 오경보에 따른 라인 정지 손실을 막기 위한 다중 센서 교차 검증과 안전 PLC(Safety PLC) 페일세이프(Fail-Safe) 연동 원칙을 제시한다.
- **검증 완료 레퍼런스 (4건)**:
  1. `[Crossref VERIFIED]` Scholz, C., et al. (2025). Sensor-Enabled Safety Systems for Human–Robot Collaboration: A Review. *IEEE Sensors Journal*. https://doi.org/10.1109/JSEN.2024.3496905
  2. `[Crossref VERIFIED]` Giallanza, A., et al. (2024). Occupational health and safety issues in human-robot collaboration: State of the art and open challenges. *Safety Science*, 169, 106313. https://doi.org/10.1016/j.ssci.2023.106313
  3. `[Crossref VERIFIED]` Robinson, N., Tidd, B., Campbell, D., Kulić, D., & Corke, P. (2023). Robotic Vision for Human-Robot Interaction and Collaboration: A Survey and Systematic Review. *ACM Transactions on Human-Robot Interaction*, 12(1), 1–66. https://doi.org/10.1145/3570731
  4. `[산업 실증 사례]` 포스코(POSCO) — 밀폐공간 유해가스 감지 장치 '스마트 세이프티 볼(Smart Safety Ball)' 개발 및 제철소·그룹사 현장 적용 사례. https://www.posco.com/

---

#### 제4장. [건설] 초연결 스마트 건설안전: BIM·디지털 트윈·AI 비전 기반 예방 플랫폼 사례 (`WikiDocs: 04`)

> **장 요약 (4줄)**  
> 전체 사고사망자의 46.9%(276명)가 발생하는 건설현장은 매일 지형·공정·투입 근로자가 변하는 비정형·동적 환경이므로 고정형 공장 안전 규칙을 그대로 이식할 수 없다. 국토교통부의 「스마트 건설 활성화 방안(S-Construction 2030)」(1,000억 원 이상 공공공사 BIM 의무화, 스마트 안전장비 간접비 계상)을 제도적 축으로 삼아, **4D BIM 좌표계 위에 AI 컴퓨터 비전·IoT 센서·혼합현실(MR) 시각 경보를 실시간 동기화**하는 통합 건설안전 아키텍처를 분석한다. 실증 사례로 현대건설의 자체 개발 플랫폼 'HIoS' 7대 통합 관제 기능을 해부하고, 다단계 하도급과 지하·터널 통신 음영지역 극복 전략을 제시한다.

- **핵심 주장**: 매일 공정과 지형이 변하는 비정형 건설현장에서는 4D BIM 위에 AI 비전, BLE/IoT 센서, MR 경보를 실시간 동기화하는 통합 건설안전 플랫폼이 추락·협착·붕괴를 동적으로 예방한다.
- **절(Section)별 상세 목차 및 요약**:
  - **`04-1.` 건설현장의 비정형·동적 위험 특성과 국토교통부 'S-Construction 2030'**: 개구부 추락·중장비 협착·가시설 붕괴의 동적 발생 특성과 공공공사 BIM 의무화·스마트 안전장비 비용 지원 제도를 정리한다.
  - **`04-2.` BIM + 컴퓨터 비전 + 혼합현실(MR) 기반 추락·중장비 협착 실시간 감지**: 4D BIM 공간 모델에 AI CCTV 객체 탐지와 혼합현실(MR) 시각 경보를 결합하여 위험구역 진입 및 PPE 미착용을 실시간 차단하는 원리를 해설한다.
  - **`04-3.` [혁신 사례] 현대건설 'HIoS(Hyundai IoT Safety System)' 7대 통합 관제**: 안전모 BLE 태그·AP·LTE/5G 통합 플랫폼으로 근로자 위치, 장비 협착, 타워크레인 충돌, 가스·풍속·붕괴, 침수·화재·감염을 통합 관제하는 실증 아키텍처를 분석한다.
  - **`04-4.` 건설 통합 플랫폼의 실무 과제: 다단계 하도급·음영지역 통신망 안정화**: 일용직·외국인 근로자 유입이 잦은 다단계 하도급 구조와 지하·터널 무선통신 음영지역에서 플랫폼 가용성을 유지하는 현장 운용 방안을 제시한다.
- **검증 완료 레퍼런스 (4건)**:
  1. `[Crossref VERIFIED]` Kulinan, A. S., Park, M., Aung, P. P. W., Cha, G., & Park, S. (2024). Advancing construction site workforce safety monitoring through BIM and computer vision integration. *Automation in Construction*, 158, 105227. https://doi.org/10.1016/j.autcon.2023.105227
  2. `[Crossref VERIFIED]` Wu, S., Hou, L., Zhang, G., & Chen, H. (2022). Real-time mixed reality-based visual warning for construction workforce safety. *Automation in Construction*, 139, 104252. https://doi.org/10.1016/j.autcon.2022.104252
  3. `[정부 정책 문서]` 국토교통부 (2022). 『스마트 건설 활성화 방안(S-Construction 2030)』. https://www.molit.go.kr/
  4. `[산업 실증 사례]` 현대건설(Hyundai E&C) — 자체 개발 통합 스마트 안전플랫폼 'HIoS(Hyundai IoT Safety System)' 7대 안전 서비스 구축 사례. https://www.hdec.kr/

---

#### 제5장. [물류] 고밀도 풀필먼트와 스마트 물류센터 안전: 지게차·AMR 충돌 방지 통합 관제 사례 (`WikiDocs: 05`)

> **장 요약 (4줄)**  
> 이커머스 고속화에 따라 대형화된 풀필먼트·메가허브 물류센터에서는 보행자·전동지게차·자율이동로봇(AMR)이 좁은 통로를 동시 공유하면서 사각지대 충돌, 컨베이어 끼임, 야간·하절기 온열·근골격계 부하가 급증하고 있다. 단순 경광등이나 바닥 표식의 한계를 넘어 **멀티스펙트럼 AI 비전 기반 인체 감지(파렛트·적재물과 보행자 정밀 구분)**와 **저지연 통신 기반 디지털 트윈 충돌 회피 관제**를 결합해 2단계 거리별 제어(경보 → 자동 서행·정지 인터록)를 구현하는 기술을 분석한다. 실증 사례로 CJ대한통운의 AI 비전 지게차 안전 분석 및 곤지암 메가허브 VR 안전체험관과 안전보건공단(KOSHA)의 중소 물류 스마트 지게차 보급 지원사업을 다룬다.

- **핵심 주장**: 보행자·전동지게차·AMR이 혼재된 고밀도 물류센터에서는 멀티스펙트럼 AI 비전 인체감지(자동 서행·정지 인터록)와 저지연 통신 기반 디지털 트윈 충돌 회피 관제가 물류 처리량과 무재해를 동시에 달성한다.
- **절(Section)별 상세 목차 및 요약**:
  - **`05-1.` 고밀도 물류센터 3대 위험: 지게차 사각지대·컨베이어 협착·온열/근골격계 부하**: 대형 물류터미널 및 저온·상온 창고에서 반복되는 전동지게차 후진·교차로 충돌, 분류기 끼임, 피킹 작업자의 온열·근골격계 재해 특성을 분석한다.
  - **`05-2.` 멀티스펙트럼 AI 비전 인체감지 및 저지연 통신 기반 디지털 트윈 충돌 회피**: 저조도·역광 창고에서도 보행자를 식별하는 멀티스펙트럼 비전 기술과 5G/UWB 저지연 통신망 기반 디지털 트윈 실시간 충돌 예측 원리를 해설한다.
  - **`05-3.` [혁신 사례] CJ대한통운 AI 비전·VR 안전체험관 및 KOSHA 스마트 지게차 지원사업**: CJ대한통운의 지게차 AI 비전 위험운행(급회전·급가속) 분석 및 곤지암 메가허브 VR 안전체험관 사례와 KOSHA '안전일터 조성지원' 전동지게차 자동 정지장치 보급 사례를 비교한다.
  - **`05-4.` 인간-AMR 혼재 물류 환경의 동선 분리, 자동 서행·정지(Interlock) 및 부하 관제**: 보행자-장비 동선 히트맵 분석, 2단계 자동 서행·정지 인터록 설계, 그리고 창고 미기후(온습도)·근골격계 자세 모니터링 통합 방안을 제시한다.
- **검증 완료 레퍼런스 (4건)**:
  1. `[Crossref VERIFIED]` Kim, H., et al. (2022). Multispectral Benchmark Dataset and Baseline for Forklift Collision Avoidance. *Sensors*, 22(20), 7953. https://doi.org/10.3390/s22207953
  2. `[Crossref VERIFIED]` Moldovan, C., Ulrich, S., Köster, V., Tiemann, J., & Lewandowski, A. (2024). Advancing Digital Twin-Based Collision Avoidance: A Comprehensive Analysis of Communication Networks for Safety-Critical Applications in Industry 4.0. *Sensors*, 24(5), 1405. https://doi.org/10.3390/s24051405
  3. `[정부 지원 기준]` 안전보건공단(KOSHA) — 『안전일터 조성지원(스마트 안전장비 지원사업)』 전동지게차 AI 인체감지·자동 서행/정지장치 품목 기준(최대 70~80% 국고 보조). https://www.kosha.or.kr/
  4. `[산업 실증 사례]` CJ대한통운 — AI 컴퓨터 비전 지게차 안전 분석(CJ로지스틱스 아메리카) 및 곤지암 메가허브 VR 안전체험관 구축 사례. https://www.cjlogistics.com/

---

### ⚖️ 제3부. 도입 전략·법적 검증·차세대 미래 (6~8장)

---

#### 제6장. 통합 안전플랫폼 도입 전략과 ROI: 현장 수용성 확보 및 중소·중견 사업장 로드맵 (`WikiDocs: 06`)

> **장 요약 (4줄)**  
> 고가의 스마트 안전장비를 도입하고도 몇 달 만에 창고에 방치되는 현장 실패의 근본 원인을 **중소기업의 '안전-디지털 격차(Safety & Digital Divide)', 불확실한 투자수익률(ROI), 그리고 착용 불편·감시 우려에 따른 작업자 저항**에서 찾는다. 이탈리아 금속가공 중소기업 실증 연구와 현장 근로자 웨어러블 수용성 횡단 조사 결과를 바탕으로 기술 중심(Top-Down) 도입의 함정을 진단한다. 이를 돌파하기 위해 직·간접 재해 비용 및 조업 중단 손실을 반영한 ROI 산정 프레임워크, KOSHA 국고 보조금(최대 70~80%) 연계 전략, 그리고 ISO 45001 PDCA 사이클과 결합된 3단계 점진적 구축 로드맵을 제시한다.

- **핵심 주장**: 스마트 안전 도입 실패의 핵심은 기술이 아니라 중소기업의 안전-디지털 격차, ROI 불확실성, 작업자 저항이므로 참여형 설계·정부 보조금 연계·3단계 점진적 로드맵이 필수적이다.
- **절(Section)별 상세 목차 및 요약**:
  - **`06-1.` 왜 스마트 안전장비는 방치되는가: 중소기업 '안전-디지털 격차' 실증 분석**: 대기업 대비 인력·예산·데이터 역량이 부족한 중소·중견 사업장(국내 사망사고의 57.6%)의 도입 장벽 4가지를 실증 논문으로 진단한다.
  - **`06-2.` 현장 작업자의 목소리: 웨어러블 착용감·신뢰도와 수용성 결정 요인**: 스마트 안전모·센서의 무게·배터리·오경보 피로와 징계 악용 우려가 현장 착용률에 미치는 영향을 횡단 설문 연구로 분석하고 참여형 개선 원칙을 도출한다.
  - **`06-3.` 스마트 안전 투자 ROI 산정 프레임워크와 정부 보조금(KOSHA) 연계 전략**: 직접 산재 보상비뿐 아니라 작업중지 명령 손실·산재보험료 할증·기업 평판 리스크를 포함한 총경제효과(ROI) 계산법과 정부 지원사업 활용법을 제시한다.
  - **`06-4.` 레거시 설비 연동과 3단계 점진적 구축 로드맵 (ISO 45001 PDCA 연계)**: 노후 설비에 비침습적 엣지 센서를 부착하는 '1단계 고위험 파일럿 → 2단계 통합 관제 → 3단계 전사 예측 최적화' 로드맵을 ISO 45001과 매핑한다.
- **검증 완료 레퍼런스 (3건)**:
  1. `[Crossref VERIFIED]` Cagno, E., Neri, A., et al. (2024). Digital solutions for workplace safety: An empirical study on their adoption in Italian metalworking SMEs. *Safety Science*, 177, 106598. https://doi.org/10.1016/j.ssci.2024.106598
  2. `[Crossref VERIFIED]` Mueller, W., et al. (2024). Worker perspectives on improving occupational health and safety using wearable sensors: a cross-sectional survey. *Annals of Work Exposures and Health*, 68(8), wxae057. https://doi.org/10.1093/annweh/wxae057
  3. `[정부 지원 제도]` 고용노동부·안전보건공단(KOSHA) — 50인 미만 사업장 대상 『안전일터 조성지원(스마트 안전장비)』 사업 가이드라인. https://www.kosha.or.kr/

---

#### 제7장. 법적 컴플라이언스 검증과 데이터 프라이버시 거버넌스: 안전과 감시의 경계 (`WikiDocs: 07`)

> **장 요약 (4줄)**  
> 통합 안전플랫폼이 **중대재해처벌법 제4조(안전보건관리체계 구축·이행)**와 **산업안전보건법 제36조(위험성평가 실시)**의 법적 의무 이행을 입증하는 신뢰 가능한 기록 시스템(System of Record)으로 인정받기 위한 감사 추적(Audit Trail) 설계 요건을 규명한다. 동시에, 작업장 AI CCTV와 생체 웨어러블이 불법 근로자 근태 감시로 변질될 법적 리스크를 국내 **개인정보 보호법(제25조·제25조의2)**과 글로벌 **EU AI Act(Regulation 2024/1689 Annex III 고위험 작업장 모니터링)** 기준으로 정밀 검토한다. 기술적 해법으로 엣지 단 안면 비식별화(Face Blurring)를 적용해도 인체 자세 추정 정확도를 유지할 수 있음을 실증 논문으로 입증하고 노사 투명 거버넌스 규약을 제시한다.

- **핵심 주장**: 중대재해처벌법 제4조·산안법 제36조의 디지털 증빙을 확보하면서도 불법 감시 논란을 차단하기 위해 개인정보 보호법·EU AI Act 기준과 엣지 안면 비식별화(Privacy-by-Design)를 아키텍처 단계부터 내재화해야 한다.
- **절(Section)별 상세 목차 및 요약**:
  - **`07-1.` 중대재해처벌법 제4조·산안법 제36조 의무 이행을 입증하는 디지털 증빙 설계**: 위험성평가 6단계, 반기 1회 이행 점검, 아차사고 조치 이력을 위변조 불가능한 타임스탬프 로그로 보존하는 컴플라이언스 데이터 모델을 설계한다.
  - **`07-2.` 개인정보 보호법(제25조·제25조의2)과 산업현장 AI CCTV·생체정보 처리 한계**: 공개·비공개 근무공간 촬영 제한, 녹음 금지, 이동형 영상기기(드론·로봇·바디캠) 촬영 표시 의무, 생체정보 별도 동의·암호화 기준을 실무 중심으로 해설한다.
  - **`07-3.` 글로벌 규제 기준선: EU AI Act(2024/1689)의 고위험 작업장 모니터링 분석**: EU AI Act Annex III가 작업장 감정·피로·행동 모니터링 AI를 고위험으로 분류하며 안전 목적 예외와 인권 침해 사이에 그은 규제 경계선을 분석한다.
  - **`07-4.` Privacy-by-Design 구현: 엣지 안면 비식별화(Face Blurring)와 노사 거버넌스**: 엣지 디바이스에서 얼굴을 즉시 비식별화하면서도 위험 자세·PPE 인식을 유지하는 기술 아키텍처와 노사협의회 데이터 활용 협약 체크리스트를 제시한다.
- **검증 완료 레퍼런스 (4건)**:
  1. `[Crossref VERIFIED]` Muhl, E. (2024). The challenge of wearable neurodevices for workplace monitoring: an EU legal perspective. *Frontiers in Human Dynamics*, 6, 1473893. https://doi.org/10.3389/fhumd.2024.1473893
  2. `[Crossref VERIFIED]` Jiang, J., et al. (2022). Effect of Face Blurring on Human Pose Estimation: Ensuring Subject Privacy for Medical and Occupational Health Applications. *Sensors*, 22(23), 9376. https://doi.org/10.3390/s22239376
  3. `[국내 법령]` 국가법령정보센터 — 『중대재해 처벌 등에 관한 법률』 제4조, 『산업안전보건법』 제36조, 『개인정보 보호법』 제25조·제25조의2. https://www.law.go.kr/
  4. `[정부 가이드라인]` 개인정보보호위원회 — 『고정형 영상정보처리기기 설치·운영 안내서』 및 『이동형 영상정보처리기기를 위한 개인영상정보 보호·활용 안내서』. https://www.privacy.go.kr/

---

#### 제8장. 차세대 스마트 안전의 미래: 멀티모달 VLM, 에이전틱 안전관제와 인간 중심 생태계 (`WikiDocs: 08`)

> **장 요약 (4줄)**  
> 단일 객체 탐지(예: "안전모 미착용")에 머무른 1세대 AI CCTV의 한계를 넘어, 복합 작업 맥락("고소작업 중 안전대 미체결 + 하부 작업자 동시 진입")을 추론하는 **도메인 특화 대규모 비전-언어 모델(LVLM)**의 최신 연구 동향을 조망한다. 이어서 안전 법령·KOSHA 지침을 실시간 근거로 검색해 위험성평가(KRAS)와 작업허가제(PTW) 초안을 자율 조율하는 **RAG 기반 에이전틱 안전관제(Agentic EHS)** 아키텍처를 제시한다. 마지막으로 생성형 AI의 환각(Hallucination)을 생명 안전 영역에서 차단하기 위한 결정론적 검증 게이트와 인간 중심(Human-in-the-Loop) 거버넌스 원칙을 정립하며 제조·건설·물류를 잇는 무재해 생태계의 비전으로 책을 마무리한다.

- **핵심 주장**: 단일 객체 탐지를 넘어 문맥 인식 LVLM, 법령·지침 근거 기반 RAG+Agentic EHS, 그리고 환각 방지 가드레일과 Human-in-the-Loop가 결합된 인간 중심 자율 예방 생태계로 진화한다.
- **절(Section)별 상세 목차 및 요약**:
  - **`08-1.` 단일 객체 탐지를 넘어: 대규모 비전-언어 모델(LVLM) 기반 문맥 인식 위험 추론**: LoRA 등 도메인 파인튜닝을 적용한 LVLM이 현장 영상 속 다중 작업자·장비·환경 간 복합 위험 관계를 자연어로 추론하는 최신 연구를 분석한다.
  - **`08-2.` LLM·RAG 기반 위험성평가(KRAS) 자동화와 에이전틱 안전관제(Agentic EHS)**: 안전보건공단 지침과 과거 아차사고 DB를 RAG로 결합한 멀티 에이전트가 위험성평가·작업전 안전점검회의(TBM) 시나리오를 자동 생성·검증하는 구조를 설계한다.
  - **`08-3.` 생성형 AI 안전관제의 환각 방지 가드레일과 Human-in-the-Loop 검증 체계**: AI에게 작업허가 단독 승인권을 배제하고, 결정론적 규칙 검증(KRAS 8점 이상 차단·노출기준 대조)과 인간 안전관리자의 최종 승인을 결합하는 스위스 치즈 AI 하네스를 제시한다.
  - **`08-4.` 맺음말: 제조·건설·물류를 잇는 데이터 기반 선제적 무재해 생태계 제언**: 3대 산업의 익명화된 아차사고·위험 패턴 데이터를 산업 생태계 차원에서 공유해 '사후 처벌에서 선제 예방'으로 나아가는 실천 로드맵을 제언한다.
- **검증 완료 레퍼런스 (3건)**:
  1. `[Crossref VERIFIED]` Kim, T., et al. (2025). Optimizing large vision-language models for context-aware construction safety assessment. *Automation in Construction*, 179, 106510. https://doi.org/10.1016/j.autcon.2025.106510
  2. `[Crossref VERIFIED]` Oral, M., et al. (2026). Usability of large language models for building construction safety risk assessment. *Engineering, Construction and Architectural Management*. https://doi.org/10.1108/ECAM-08-2024-1143
  3. `[Crossref VERIFIED]` Speiser, K., et al. (2025). Risk Assessment for Construction Safety with Retrieval-Augmented Generation and Agentic Artificial Intelligence. *Lecture Notes in Civil Engineering* (Springer). https://doi.org/10.1007/978-981-96-8769-5_29
