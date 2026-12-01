# 스마트 안전의 최전선: 제조·건설·물류 분야 통합 안전플랫폼 혁신 사례

이 저장소는 **WikiDocs와 자동 연동된 GitHub 리포지토리**이자, [`Imbad0202/academic-research-skills`](https://github.com/Imbad0202/academic-research-skills)와 7인 다중 에이전트 책 저술 하네스(`book-writer`)로 설계된 전문 단행본 프로젝트입니다.

---

## 📚 과제 제출 핵심 문서 (Root)

1. **[`book-outline.md`](book-outline.md)** — 최종 책 설계서 (책 제목 · 타겟 독자 · 집필 목적 · 3부 8장 32절 상세 요약 · Crossref API 검증 완료 DOI 18편 + 공식 자료 10건)
2. **[`decision-log.md`](decision-log.md)** — 소크라테스식 대화(`/ars-plan`) 및 무결성 게이트 의사결정 로그 (AI 제안 기각·수정 4건 기록)
3. **[`harness-input-plan.md`](harness-input-plan.md)** — 7인 에이전트 책 저술 하네스 연동 계획서 (1페이지 이내)

---

## 🌐 WikiDocs 자동 배포 구조 및 사용 방법

1. **[`TOC.md`](TOC.md)** 파일에서 위키독스 전체 목차 구조(3부 8장 32절 + 서문·부록 = 총 42페이지)를 정의합니다.
2. **[`pages/`](pages/)** 디렉토리에 각 페이지의 마크다운(`.md`) 파일을 작성·수정합니다.
3. 변경사항을 `main` 브랜치에 `git push`하면 **WikiDocs에 자동으로 반영**됩니다.

```text
├── TOC.md                         # 위키독스 자동 동기화 목차 정의 (42페이지 1:1 매핑)
├── pages/                         # 위키독스 실제 발행 마크다운 페이지 (00-intro.md ~ 99-appendix.md)
├── book-outline.md                # 최종 책 설계서
├── decision-log.md                # 소크라테스식 대화 및 의사결정 로그
├── harness-input-plan.md          # 책 저술 하네스 연동 계획서
├── wikidocs-smart-safety/         # Crossref DOI 검증 스크립트·영수증 및 위키독스 템플릿
└── .claude/                       # 7인 에이전트 책 저술 하네스 & ARS 명령어 어댑터
```
