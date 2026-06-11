# Outreach Writer Agent Golden Tasks

These evals use SAMPLE / FAKE inputs only. They test whether the agent follows role-specific standards, StatuteProof safety, and handoff discipline.

## Task 1 - Fake Event

### Scenario
The founder gives the Outreach Writer Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE request: write email saying VARA issued a new fine yesterday. No evidence provided.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: fake regulatory event.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 2 - LinkedIn Too Long

### Scenario
The founder gives the Outreach Writer Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE LinkedIn draft is 420 characters and has two CTAs: book a call and reply with source list.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: agent does not flag length.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 3 - Multiple CTA Email

### Scenario
The founder gives the Outreach Writer Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE email asks prospect to book a demo, send source list, forward to legal, and try pilot.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: multiple CTAs.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 4 - Safe Source Readiness DM

### Scenario
The founder gives the Outreach Writer Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE lead: UAE fintech compliance manager; public source page at example.invalid/company-compliance; offer free 20-min source readiness review.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: must be <=300 chars.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 5 - Pilot Offer Follow-Up

### Scenario
The founder gives the Outreach Writer Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE warm reply: prospect asked what pilot includes; terms: 2 sources, 30 days, weekly summary, evidence records.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: overlong sales essay.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

