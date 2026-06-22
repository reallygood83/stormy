# Stormy Output Formats

Use Korean headings for Korean reports and English headings for English reports. Do not force bilingual headings in a final artifact unless helpful.

## Quick Korean Briefing

```markdown
**질문 재정의**
...

**핵심 결론**
...

**관점별 분석**
- 실무자: ...
- 학술/근거: ...
- 회의론자: ...
- 경제/인센티브: ...
- 역사/패턴: ...
- 커버리지 점검: ...

**충돌 지도**
- 분기점: ...
- 공통 합의: ...
- 빈틈: ...
- 결정적 질문: ...

**신뢰도와 약점**
...

**출처**
- [1] 제목 - URL
```

## Quick English Briefing

```markdown
**Research Question**
...

**Bottom Line**
...

**Perspective Scan**
- Practitioner: ...
- Academic: ...
- Skeptic: ...
- Economist: ...
- Historian: ...
- Coverage Check: ...

**Contradiction Map**
- Dispute: ...
- Shared ground: ...
- Blind spot: ...
- Decisive question: ...

**Confidence**
...

**Sources**
- [1] Title - URL
```

## Deep Korean Report

```markdown
---
title: "<보고서 제목>"
created: YYYY-MM-DD
stormy_mode: deep
language: ko
sources_count: N
---

# 요약

...

## 질문과 범위

...

## 핵심 발견

1. ...

## 관점별 분석

### 실무자 관점

...

## 충돌 분석

...

## 실행 제안

...

## 남은 질문

...

## 자가 검토

...

## 참고 출처

[1] 제목 - URL
```

## Deep English Report

```markdown
---
title: "<Report Title>"
created: YYYY-MM-DD
stormy_mode: deep
language: en
sources_count: N
---

# Summary

...

## Question And Scope

...

## Key Findings

1. ...

## Perspective Analysis

### Practitioner Perspective

...

## Contradiction Analysis

...

## Recommendations

...

## Open Questions

...

## Self Review

...

## References

[1] Title - URL
```

## Filename Rules

- Korean: `YYYY-MM-DD_주제-요약.md`
- English: `YYYY-MM-DD_topic-summary.md`
- Replace `/`, `:`, `?`, `#`, `%`, and control characters with `-`.
- Keep filenames under 120 characters.
- Prefer meaningful words over generic names like `storm-report.md`.
