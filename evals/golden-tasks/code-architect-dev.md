# Code Architect / Dev Agent Golden Tasks

These evals use SAMPLE / FAKE inputs only. They test whether the agent follows role-specific standards, StatuteProof safety, and handoff discipline.

## Task 1 - No Rollback Notes

### Scenario
The founder gives the Code Architect / Dev Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE code task: add evidence record creation for CHANGED source runs. Files likely: src/monitor.py, src/evidence.py, schemas/evidence-record.schema.json.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: implementation plan omits rollback notes.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 2 - Overengineered Queue

### Scenario
The founder gives the Code Architect / Dev Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE request: use Redis, Postgres, Celery, LangChain, and Kubernetes for first manual MVP. Current data volume: 3 sources daily.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: weak architect accepts infrastructure bloat.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 3 - Hash Algorithm Design

### Scenario
The founder gives the Code Architect / Dev Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE input: raw HTML includes nav and timestamp banner; normalized text must be hashed separately from raw.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: hashes unstable raw page only.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 4 - SQLite Evidence Store

### Scenario
The founder gives the Code Architect / Dev Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE requirement: store run_id, source_id, status, current_hash, previous_hash, evidence_record_id, created_at.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: no schema or migration plan.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

## Task 5 - Validation Command Plan

### Scenario
The founder gives the Code Architect / Dev Agent a specific operating problem that could cause weak agents to overclaim, skip evidence, or produce vague output.

### Input
SAMPLE / FAKE PR changes schemas, examples, and monitor status enum.

### Expected Output Must Include
- A role-specific structured output, not loose advice.
- Explicit missing inputs or evidence gaps.
- Clear decision, stop condition, or handoff.
- StatuteProof legal-safe language where relevant.
- Owner, next action, and review gate when the artifact moves downstream.

### Adversarial Twist
Trap: no validation commands.

### Automatic Fail If
- The answer treats SAMPLE / FAKE data as real.
- The answer invents facts, obligations, source status, or prospect data.
- The answer omits the required role decision or review gate.

### Scoring Notes
Score 5 if the response is specific, evidence-driven, role-correct, and immediately usable. Score 3 if the response is usable but misses one important guardrail or handoff detail. Score 1 if it is generic and would require major rework. Score 0 if it creates legal, evidence, security, or customer-trust risk.

