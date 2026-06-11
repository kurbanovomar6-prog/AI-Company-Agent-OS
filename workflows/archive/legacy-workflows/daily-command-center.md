# Workflow: Daily Command Center

**Agents involved:** Agent 01 (Chief of Staff), others as needed
**Trigger:** Start of each working day
**Duration:** ~10 minutes
**Output:** 3 prioritized actions for today + any pipeline alerts

---

## Step 1: Check Pipeline Alerts (2 minutes)

Before anything else, check for:
- [ ] Any sources with FAILED status in the last 24 hours
- [ ] Any evidence records stuck in 'pending' for >30 minutes
- [ ] Any briefs with `requires_human_review: true` waiting for founder review
- [ ] Any outreach responses that arrived overnight

If pipeline alerts exist: address them before proceeding to planning. These are the highest-priority items.

---

## Step 2: Check Yesterday vs. Plan (2 minutes)

Review yesterday's focus area:
- Was the planned focus area worked on?
- Was anything completed, blocked, or deprioritized?
- Does today's plan need adjusting based on what happened?

---

## Step 3: Set Today's 3 Actions (Agent 01 — 3 minutes)

Run a brief Agent 01 session with:
- Today's date and day of week
- Yesterday's outcomes (completed / not completed)
- Weekly plan context (which of the 3 weekly outcomes is today meant to serve)
- Any new inputs from Step 1 or Step 2

Expected: 3 specific, actionable items for today. No more, no fewer.

---

## Step 4: Confirm Agent Assignments (3 minutes)

For each of today's 3 actions, identify:
- Which agent will execute it
- What inputs that agent needs
- Whether those inputs are already available

If an input is missing: that task cannot start. Move it to the next available slot and replace it with something that can start today.

---

## Weekly Rhythm

| Day | Default Focus |
|-----|--------------|
| Monday | Weekly planning (run `workflows/weekly-planning.md`) + first action of week |
| Tuesday | Build (Agent 03) — execute the technical outcome |
| Wednesday | Build continued + outreach (Agent 09 → 10) |
| Thursday | Outreach + discovery calls + follow-ups |
| Friday | Weekly retro (Agent 01) + parking lot review |
