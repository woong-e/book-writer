# 06-4. 레거시 설비 연동과 3단계 점진적 구축 로드맵 (ISO 45001 PDCA 연계)

> **📌 한 줄 요약**: 노후 설비 비침습 엣지 부착부터 1단계 파일럿 → 2단계 통합 관제 → 3단계 예측 최적화로 이어지는 ISO 45001 연계 로드맵을 설계합니다.

---

## 1. 현장 문제 제기 (Why-First)

노후 설비 비침습 엣지 부착부터 1단계 파일럿 → 2단계 통합 관제 → 3단계 예측 최적화로 이어지는 ISO 45001 연계 로드맵을 설계합니다. 기존 사후 처방식 서류 관리와 분절된 단독 안전장비(사일로) 환경에서는 위험 징후가 실시간 조치로 이어지지 못해 동일한 유형의 중대재해가 반복됩니다.

## 2. 핵심 아키텍처 및 분석 관점

* **소속 장 핵심 주장**: 스마트 안전플랫폼 프로젝트가 실패하는 주된 원인은 기술 성능 부족이 아니라 중소·중견 사업장의 '안전-디지털 격차(Safety & Digital Divide)', 불명확한 투자수익률(ROI), 그리고 착용 불편·감시 우려에 따른 현장 작업자의 저항이다. 참여형 설계·정부 보조금 연계·3단계 점진적 로드맵이 성공의 필수 조건이다.
* **설계 초점**: 본 절은 `book-outline.md` 및 `decision-log.md`의 장별 경계 규약에 따라 타 장과의 중복을 배제하고, 해당 절 고유의 기술·법규·운영 트레이드오프를 검증된 1차 근거와 함께 전개합니다.

| 비교 항목 | 기존 사일로(Silo) 방식 | 통합 스마트 안전플랫폼 방식 |
| :--- | :--- | :--- |
| **위험 감지** | 단독 센서·육안 순찰 의존 | AI 비전·IoT·위치 데이터 멀티모달 융합 |
| **대응 속도** | 구두 보고·사후 조치 (지연) | 엣지 실시간 경보 및 설비 인터록(Interlock) |
| **법적 증빙** | 서류·엑셀 수기 기록 | 타임스탬프 기반 위변조 방지 Audit Trail |

## 3. 🏭 실증 사례 및 근거 연결

> **연계 사례**: **중소기업 스마트 안전 도입 장벽 실증(Cagno et al., 2024) × 한국 KOSHA 보조사업 연계**  
> 초기 비용·ROI 불확실성·기술 역량 부족을 해결하기 위해 고위험 단일 공정 파일럿 + KOSHA 안전일터 조성지원(최대 70~80% 국고 보조) + SaaS 경량 플랫폼 결합 모델 제시

## 4. 📚 본 절의 검증된 주요 근거

1. Cagno, E., Neri, A., et al. (2024). Digital solutions for workplace safety: An empirical study on their adoption in Italian metalworking SMEs. *Safety Science*, 177, 106598. https://doi.org/10.1016/j.ssci.2024.106598
2. Mueller, W., et al. (2024). Worker perspectives on improving occupational health and safety using wearable sensors: a cross-sectional survey. *Annals of Work Exposures and Health*, 68(8), wxae057. https://doi.org/10.1093/annweh/wxae057
3. 고용노동부·안전보건공단(KOSHA) — 50인 미만 사업장 대상 『안전일터 조성지원(스마트 안전장비)』 사업 가이드라인. https://www.kosha.or.kr/

---

> **➡️ 다음 페이지 안내**: 이것으로 제06장을 마칩니다. 다음 [07. 법적 컴플라이언스 검증과 데이터 프라이버시 거버넌스: 안전과 감시의 경계](07-compliance-privacy-governance.md)에서 논의를 확장합니다.
