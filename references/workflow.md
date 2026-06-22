# Stormy Workflow

Use this reference when running a real `/storm` or `stormy` research task.

## 1. Frame

Rewrite the user topic into a clear research question.

Identify:

- Decision context
- Audience
- Time sensitivity
- Risk level
- Desired output: briefing, article outline, decision memo, lesson plan, investment memo, policy memo, or general note
- Save intent: chat-only or Markdown report

Choose mode:

- `quick`: narrow topic, low risk, user needs a fast answer
- `deep`: disputed topic, current topic, high-stakes decision, report request, or explicit "deep research"

## 2. Search-Capability Scan

Before factual claims, identify which retrieval routes are actually available in the current runtime.

Use what exists in this order:

1. Built-in web/search/extract tools
2. Domain tools such as docs, papers, finance, GitHub, legal, or data tools
3. Browser automation or URL fetchers
4. Research-capable subagents, only for bounded independent retrieval tasks
5. CLI tools such as `curl` or `gh` when appropriate

For `quick`, this scan can be one sentence in your own working context. For `deep`, show a short checkpoint:

```markdown
**검색 채널 / Retrieval Channels**
- Web search: available
- Domain tools: official docs, papers, finance, etc. as relevant
- Fallback: browser or CLI fetch
```

If no public retrieval channel is available, stop and explain that grounded research cannot be completed in this runtime.

## 3. Source Retrieval

Retrieve before perspective synthesis.

For each source, track:

- Citation number
- Title
- URL
- Date, version, or publication time if available
- Source type
- Supported claim
- Limitation or bias

Use source numbers consistently. Reuse the same number for repeated citations.

## 4. Perspectives

Generate 4-5 adversarial perspectives plus one coverage perspective.

Default adversarial perspectives:

- Practitioner: everyday operational reality
- Academic: evidence quality and theory
- Skeptic: strongest counterargument
- Economist: incentives, cost, power, and market structure
- Historian: precedent and pattern recognition

Adapt to the domain:

- Education: teacher, student, administrator, policymaker, parent, edtech operator
- Product: user, buyer, builder, competitor, regulator
- Investment: bull, bear, operator, macro, capital allocator
- Policy: citizen, agency, industry, legal, historical
- Technology/API: user developer, maintainer, security, performance, ecosystem

Always add:

- Coverage perspective: systematically decomposes the topic into standard subtopics so basic ground is not missed.

For `deep`, show the perspective checkpoint before retrieval expansion:

```markdown
**관점 설계 / Perspective Plan**
1. ...
```

## 5. Questions

For each adversarial perspective, create 2-3 research questions that reveal that perspective's unique concerns.

For the coverage perspective, create a standard topic checklist. Examples:

- Definition and scope
- Mechanism or causal model
- Evidence base
- Current status
- Costs and incentives
- Risks and side effects
- Alternatives and comparisons
- Regulation or governance
- Open questions

For `deep`, show a compact question checkpoint before searching.

## 6. Grounded Answers

Answer each question from retrieved sources only.

Rules:

- Put citation numbers beside factual claims.
- If the source does not answer the question, say the evidence is insufficient.
- Do not fill gaps from model memory.
- Prefer primary evidence over commentary.

## 7. Contradiction Map

Extract:

- Direct contradictions: claims that cannot all be true
- Evidence strength: which side is better supported and why
- Shared ground: what most perspectives accept
- Blind spot: what no source or perspective adequately addressed
- Decisive question: the one answer that would change the conclusion most

Do not smooth conflicts into fake consensus.

## 8. Synthesis

For quick mode, produce a concise briefing.

For deep mode, produce a report-like synthesis:

- Executive summary
- Key findings ranked by reliability
- Perspective analysis
- Contradiction map
- Actionable recommendation or implication
- Frontier question
- Sources

Each key finding includes:

- Reliability: high, medium, low
- Supporting perspectives
- Challenging perspectives
- Source basis

## 9. Peer Review

Before finalizing, critique the output:

- Confidence score for key findings
- Weakest claim and what would verify it
- Source bias or overrepresented perspective
- Missing sixth perspective
- Citation mismatch risk
- What a strict reviewer would ask to fix

For final answers, include the peer review compactly unless the user requested a full report.
