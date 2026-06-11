# Workflow: Discovery Call

**Agents involved:** Agent 01 (Chief of Staff), Agent 09 (ICP Lead Research)
**Trigger:** A lead responds positively and agrees to a call
**Output:** Call prepared, outcomes logged, next steps defined

---

## Step 1: Pre-Call Prep (Agent 09 + Agent 01)

24 hours before the call:

**From Agent 09 lead record:**
- Review: company name, license type, contact title
- Review: regulatory events relevant to their license
- Review: any prior outreach and their response

**Prepare from Agent 01:**
- What is the specific outcome we want from this call?
  (Usually: confirm they have the problem, confirm they would pay, get a next step)
- What is the one thing we must learn? (validation question)
- What is the pilot offer we will make?

---

## Step 2: Call Structure

**Opening (2 minutes):**
"Thanks for taking the time. I want to understand how your team currently handles VARA monitoring — is it something you do manually or do you have a process?"

**Discovery (10 minutes):**
- How do you currently track VARA / CBUAE guidance changes?
- What happens when you miss a change?
- How much time does your compliance function spend on regulatory monitoring per week?
- What would make you confident in a monitoring tool from a vendor perspective?

**Demo or description (5–7 minutes):**
- "Here's what we do and what the output looks like." (show brief format, evidence trail)
- "When VARA published [recent change], our system detected it at [time], verified it with a SHA-256 hash, and generated this brief within 2 hours."

**Offer (3 minutes):**
- "We're offering a 3-month pilot at $200/month for VARA and CBUAE monitoring."
- "You can cancel any time. We can start this week."

**Close:**
- "Is this something you'd want to try?"
- If yes: agree next step (trial start, contract, invoice)
- If not sure: "What would you need to see before committing?"

---

## Step 3: Post-Call Logging (Agent 09)

Immediately after the call, update the lead record:
- `response_status`: positive / negative / interested_but_not_ready
- `outreach_status`: updated based on outcome
- Notes: what the prospect said about their current monitoring process
- Customer signal: any feature request or concern raised → send to Agent 01 / Agent 02

---

## Step 4: Post-Call Actions (Agent 01)

If prospect said yes or maybe:
- Update weekly plan to prioritize onboarding this customer
- If a feature was requested as a condition: pass to Agent 02 for user story

If prospect said no:
- Log the reason
- Check if the reason suggests an ICP adjustment (pass to Agent 09)

---

## Questions That Validate the ICP

Questions that confirm the primary ICP is correct:
- "We track VARA manually — it's a pain." ✓
- "I check the VARA site every Friday but I'm worried I'm missing things." ✓
- "Our legal team needs something with an audit trail." ✓
- "We'd consider a tool if it was under $500/month." ✓

Signals that suggest the lead is outside the ICP:
- "We have a compliance team of 20." → too large
- "Our law firm handles all regulatory tracking." → different buyer
- "We're pre-launch, not regulated yet." → too early stage
