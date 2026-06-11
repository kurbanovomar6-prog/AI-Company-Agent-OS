# Workflow: Lead to Outreach

**Agents involved:** Agent 09, Agent 10, Agent 05
**Trigger:** Ready to start an outreach batch, or a new compliance brief provides a regulatory hook
**Output:** Approved outreach messages ready to send

---

## Step 1: Qualify Leads (Agent 09)

Identify the source of leads:
- Option A: Research from VARA register (fresh leads)
- Option B: Match existing qualified leads to a new brief's affected entity type
- Option C: Review the existing lead queue for leads at a new follow-up stage

Run Agent 09 with the appropriate input.

Verify each lead record:
- [ ] License confirmed from public register (with source URL)
- [ ] Contact title confirmed from LinkedIn or company website
- [ ] Qualification status: "qualified" (not "disqualified")
- [ ] Regulatory hook identified (if a current brief is available)
- [ ] Personalisation hook written (specific enough to pass the swap test)

---

## Step 2: Determine Message Type Per Lead

For each qualified lead, identify the message type:
- First contact: `outreach_status: not_started`
- Follow-up 1: `outreach_status: sent` AND 6–7 days since first contact, no response
- Follow-up 2: `outreach_status: sent` AND 14+ days since first contact, no response
- Demo invite: `response_status: positive`
- Pilot offer: `response_status: positive` AND expressed interest in trialing

---

## Step 3: Write Messages (Agent 10)

Run Agent 10 with each lead record and the message type.

Verify each message:
- [ ] Contains a personalisation sentence specific to this lead
- [ ] Contains exactly one offer
- [ ] Meets the word count limit (DM <300 chars, email <150 words, follow-up <80 words)
- [ ] No forbidden phrases
- [ ] Short disclaimer on cold emails

---

## Step 4: Legal Language Review (Agent 05)

Submit the full batch (all messages) to Agent 05 for review.

Expected: APPROVED or SEND AFTER FIXES.

If SEND AFTER FIXES:
- Apply fixes to flagged messages.
- Re-submit the full batch.

Do not send any message from the batch until the full batch is approved.

---

## Step 5: Send and Log

After Agent 05 approval:
- [ ] Send messages via the appropriate channel (LinkedIn / email)
- [ ] Update lead records: set `outreach_status: sent`, `last_contact_date`
- [ ] Log batch in `memory/outreach-log.md`

---

## Step 6: Monitor Responses

For each response received:
- Positive: update `outreach_status: positive`, hand off to Agent 01 for discovery call prep
- Negative: update `outreach_status: closed_negative`, log reason if given
- No response after 6 days: trigger follow-up 1 (repeat from Step 2 for this lead)
- No response after 14 days: trigger follow-up 2 (graceful close)

---

## Decision Points

| Condition | Action |
|-----------|--------|
| Lead is "disqualified" | Do not write or send messages. Remove from batch. |
| Lead has been sent 3 messages with no response | No further outreach for 60 days. |
| Agent 05 finds HIGH RISK | Fix before sending. Do not send unflagged messages from the same batch. |
| Positive response received | Switch to conversation mode. Do not send template follow-ups. |
