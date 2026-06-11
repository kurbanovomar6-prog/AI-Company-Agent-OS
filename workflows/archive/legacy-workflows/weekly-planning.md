# Workflow: Weekly Planning

**Agents involved:** Agent 01 (Chief of Staff)
**Trigger:** Every Monday morning
**Output:** Weekly plan with 3 outcomes, do-not-do list, daily focus, top risk, parking lot

---

## Step 1: Gather Inputs

Before running Agent 01, collect:
- [ ] Last week's plan (from `memory/weekly-plans.md` — last entry)
- [ ] Customer signals from the past week (any discovery call outcomes, responses, feedback)
- [ ] Current revenue and customer count
- [ ] Any new blocking events or schedule changes

---

## Step 2: Run Agent 01 — Chief of Staff

Copy the starter prompt from `agents/01-chief-of-staff/system-prompt.md`.

Fill in:
- Last week's outcomes (completed / not completed)
- Customer signals
- Revenue
- New events

---

## Step 3: Validate the Weekly Plan

Run the quality checklist from `agents/01-chief-of-staff/quality-checklist.md`:
- [ ] Exactly 3 outcomes
- [ ] At least one outcome is revenue-focused
- [ ] Do-not-do list has 2+ explicit exclusions
- [ ] Daily focus is assigned for each working day
- [ ] Top risk is specific with a mitigation action

---

## Step 4: Save the Plan

Append the approved plan to `memory/weekly-plans.md`.

---

## Step 5: Distribute Work

For each outcome in the weekly plan:
- Identify which agent(s) will execute it.
- Confirm those agents have the inputs they need.
- If a user story is needed: trigger `workflows/code-review.md` starting at Agent 02.
- If outreach is needed: trigger `workflows/lead-to-outreach.md` starting at Agent 09.
- If a brief needs to be sent: confirm evidence record exists; trigger `workflows/monitoring-to-brief.md`.

---

## Expected Duration

- Input gathering: 5 minutes
- Agent 01 session: 10 minutes
- Validation and save: 5 minutes
- Total: ~20 minutes
