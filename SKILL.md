---
name: stormy
description: Source-grounded bilingual STORM research workflow for Korean or English research topics. Use when the user invokes /stormy, $stormy, stormy, /storm, asks for STORM-style research, deep research, source-grounded briefing, multi-perspective analysis, contradiction mapping, cited report writing, or asks to save a research report to Obsidian/Markdown. Supports setup for a default report save path.
---

# Stormy Research

Run a source-grounded, multi-perspective research workflow inspired by Stanford STORM. Optimize for Korean and English output, real retrieval, explicit citations, contradiction mapping, and optional Obsidian-ready report delivery.

This skill behaves as `stormy` for public distribution. Local installations may also expose it as `/storm` for backward compatibility.

## Commands

```text
/stormy <topic>
/stormy quick <topic>
/stormy deep <topic>
/stormy save <topic>
/stormy setup
```

- `quick`: Produce a compact cited briefing. Use for interactive decisions and short notes.
- `deep`: Run the full process with search-capability scan, visible checkpoints, inline citations, outline, report, and peer review.
- `save`: Run the suitable mode and save the final Markdown report to the configured report directory.
- `setup`: Configure the default report directory. See `references/setup.md`.
- No mode: Choose `quick` for narrow/low-risk topics and `deep` for high-stakes, current, disputed, or report-like requests.

If no topic is provided outside `setup`, ask one concise question for the topic.

## Language

Default to the user's language. For Korean input, write natural Korean with source titles left in their original language when helpful. For English input, write polished English. For mixed input, choose the language that best matches the requested deliverable.

Use bilingual terms only when they improve clarity:

```text
충돌 지도(contradiction map)
출처 기반 주장(source-grounded claim)
```

Avoid machine-translated Korean, overly literal English, and exaggerated claims such as "PhD-level."

## Core Workflow

For the detailed reusable workflow, read `references/workflow.md` when running a real research task.

Minimum sequence:

1. Frame the topic as a research question and identify audience, decision context, time sensitivity, and desired artifact.
2. Discover or choose usable retrieval channels before making factual claims.
3. Retrieve credible sources first; do not treat simulated personas as evidence.
4. Generate 4-5 adversarial perspectives plus one coverage perspective.
5. Turn each perspective into research questions, then answer with retrieved sources.
6. Build a contradiction map: disagreements, shared ground, blind spots, and decisive question.
7. Synthesize a briefing or report with reliability labels and citations.
8. Peer review the result for weak claims, source bias, missing perspectives, and citation mismatch.
9. Save only when requested or clearly implied.

## Retrieval Standard

Browse or otherwise retrieve current sources when the topic concerns money, health, law, education policy, current events, product details, public figures, prices, market data, software APIs, or anything likely to have changed.

Prefer:

1. Primary sources: official docs, papers, filings, standards, laws, datasets, original announcements
2. Reputable specialist sources or journalism
3. Secondary explainers only as context

For `quick`, collect 3-5 solid sources when possible. For `deep`, collect enough sources to support the report, usually 8-15, while avoiding padding.

If retrieval is unavailable, clearly label the output as an unverified reasoning draft and do not present it as research.

## Output Shapes

Read `references/output-formats.md` when producing a saved report or full deep report.

Default quick answer:

```markdown
**질문 재정의 / Research Question**
...

**핵심 결론 / Bottom Line**
...

**관점별 분석 / Perspectives**
...

**충돌 지도 / Contradiction Map**
...

**신뢰도와 약점 / Confidence**
...

**출처 / Sources**
- [1] ...
```

Deep reports should include inline citation numbers like `[1]` for factual claims and a matching source list.

## Saving Reports

Use `references/setup.md` for setup and save behavior.

Configuration lives at:

```text
~/.stormy/config.json
```

If the config is missing, prefer this default only when it exists:

```text
~/Documents/LearningMaster/000-Inbox
```

Otherwise ask for a report directory during `/storm setup`. Saved filenames should be descriptive, filesystem-safe, and language-appropriate.

## Guardrails

- Do not invent sources, URLs, citations, dates, or paper findings.
- Do not let five simulated perspectives share unsourced model memory.
- Do not overclaim private motives, hidden internals, causal effects, or investment certainty.
- Separate verified claims, source-backed interpretation, and hypotheses.
- For finance, law, health, policy, and education decisions, include concrete dates and current-source verification.
- If a claim cannot be supported by sources, say so and identify the evidence needed.

## Quality Bar

A good Stormy result lets the user see:

- What is probably true
- What is disputed
- Which perspectives disagree and why
- Which sources support each claim
- What remains uncertain
- What decision, action, or next research question follows
