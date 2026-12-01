# 07-3. 글로벌 규제 기준선: EU AI Act(2024/1689)의 고위험 작업장 모니터링 분석

> **📌 한 줄 요약**: Muhl(2024)의 EU 법제 분석을 토대로 EU AI Act Annex III가 작업장 생체·피로 모니터링에 부과하는 고위험 규제와 안전 예외 경계를 검토합니다.

---

## 1. 현장 문제 제기 (Why-First)

Muhl(2024)의 EU 법제 분석을 토대로 EU AI Act Annex III가 작업장 생체·피로 모니터링에 부과하는 고위험 규제와 안전 예외 경계를 검토합니다. 기존 사후 처방식 서류 관리와 분절된 단독 안전장비(사일로) 환경에서는 위험 징후가 실시간 조치로 이어지지 못해 동일한 유형의 중대재해가 반복됩니다.

## 2. 핵심 아키텍처 및 분석 관점

* **소속 장 핵심 주장**: 통합 안전플랫폼이 중대재해처벌법 제4조·산업안전보건법 제36조의 법적 증빙(System of Record)으로 인정받으면서도 불법 근로자 감시 논란을 차단하려면, 국내 개인정보 보호법(제25조·제25조의2), EU AI Act(Annex III 고위험 작업장 모니터링), 그리고 엣지 안면 비식별화(Privacy-by-Design)를 아키텍처 단계부터 내재화해야 한다.
* **설계 초점**: 본 절은 `book-outline.md` 및 `decision-log.md`의 장별 경계 규약에 따라 타 장과의 중복을 배제하고, 해당 절 고유의 기술·법규·운영 트레이드오프를 검증된 1차 근거와 함께 전개합니다.

| 비교 항목 | 기존 사일로(Silo) 방식 | 통합 스마트 안전플랫폼 방식 |
| :--- | :--- | :--- |
| **위험 감지** | 단독 센서·육안 순찰 의존 | AI 비전·IoT·위치 데이터 멀티모달 융합 |
| **대응 속도** | 구두 보고·사후 조치 (지연) | 엣지 실시간 경보 및 설비 인터록(Interlock) |
| **법적 증빙** | 서류·엑셀 수기 기록 | 타임스탬프 기반 위변조 방지 Audit Trail |

## 3. 🏭 실증 사례 및 근거 연결

> **연계 사례**: **엣지 안면 비식별화(Face Blurring) 기반 프라이버시 보존 AI 안전관제 (Jiang et al., 2022)**  
> 작업자 얼굴 영역을 엣지 단에서 즉시 블러 처리해 개인 식별을 차단하면서도 위험 자세·인체 관절 추정(Human Pose Estimation) 정확도를 실무 수준으로 유지함을 실증

## 4. 📚 본 절의 검증된 주요 근거

1. Muhl, E. (2024). The challenge of wearable neurodevices for workplace monitoring: an EU legal perspective. *Frontiers in Human Dynamics*, 6, 1473893. https://doi.org/10.3389/fhumd.2024.1473893
2. Jiang, J., et al. (2022). Effect of Face Blurring on Human Pose Estimation: Ensuring Subject Privacy for Medical and Occupational Health Applications. *Sensors*, 22(23), 9376. https://doi.org/10.3390/s22239376
3. 국가법령정보센터 — 『중대재해 처벌 등에 관한 법률』 제4조, 『산업안전보건법』 제36조, 『개인정보 보호법』 제25조·제25조의2. https://www.law.go.kr/
4. 개인정보보호위원회 — 『고정형 영상정보처리기기 설치·운영 안내서』 및 『이동형 영상정보처리기기를 위한 개인영상정보 보호·활용 안내서』. https://www.privacy.go.kr/

---

> **➡️ 다음 페이지 안내**: 다음 [07-4. Privacy-by-Design 구현: 엣지 안면 비식별화(Face Blurring)와 노사 거버넌스](07-4-privacy-by-design.md) 페이지에서 이어서 살펴봅니다.
