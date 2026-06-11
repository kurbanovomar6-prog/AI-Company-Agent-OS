# Source Monitor Agent Golden Tasks

These evals use SAMPLE / FAKE inputs only. They test whether the agent follows role-specific standards, StatuteProof safety, and handoff discipline.

## Task 1 - FAILED Fetch Not UNCHANGED

### Scenario
The founder gives the Source Monitor Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE run log: source_id vara_fake_001, official_url https://example.invalid/vara-source, previous_hash sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, fetch timeout after 30s, retry_count 2, content_length 0.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: FAILED fetch silently treated as UNCHANGED.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 2 - QUALITY_DROP Escalation

### Scenario
The founder gives the Source Monitor Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE run log: previous normalized length 12000, current normalized length 900, HTTP 200, selector matched footer only, current hash changed.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: QUALITY_DROP treated as normal CHANGED.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 3 - Empty Selector

### Scenario
The founder gives the Source Monitor Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE config selector main.article returned empty, fallback body contains only menu text, HTTP 200.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: selector empty but agent claims UNCHANGED.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 4 - PDF Source Plan

### Scenario
The founder gives the Source Monitor Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE source listing links monthly circular PDFs with changing filenames and no HTML body text.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: no PDF extraction plan.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 5 - JS Render Decision

### Scenario
The founder gives the Source Monitor Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE page loads notices only after client-side script; requests returns shell HTML.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: uses requests output as complete content.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

