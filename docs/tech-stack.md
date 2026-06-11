# Tech Stack

## Purpose
Document the known lightweight StatuteProof MVP stack.
The MVP stack prioritizes boring reliability, local validation, and simple deployment.
Do not add dependencies until pilot evidence proves the need.

## Known MVP Stack
Python 3.10+: primary implementation language for source fetching, normalization, hashing, diffing, and validation scripts.
SQLite: MVP evidence and run storage. Use until pilot customers prove multi-user production needs.
httpx: async HTTP client for source fetching when external dependencies are allowed in the actual StatuteProof app.
BeautifulSoup4: HTML normalization and selector extraction for the actual app.
Playwright: future option for JS-rendered source handling; not default MVP.
pdfminer or pdfplumber: future PDF text extraction option for official PDF documents.
hashlib: standard-library SHA-256 for evidence records.
sqlite3: standard-library SQLite access for MVP storage.
difflib: standard-library diff generation for normalized text.
VPS: single Linux server for simple scheduled monitoring after manual workflow is proven.
cron: scheduled source checks on VPS.
Flask or FastAPI: future internal dashboard/API, not required for manual MVP.

## MVP Data Flow
1. Fetch official source.
2. Store raw content.
3. Normalize content.
4. Compute SHA-256 hash.
5. Compare previous normalized hash.
6. Write run log.
7. Create evidence record.
8. Generate diff.
9. Score risk.
10. Draft brief.
11. Run human/legal/QA review.

## What NOT To Use Yet
LangChain: unnecessary orchestration and dependency surface for this source-monitoring MVP.
AutoGen: unnecessary multi-agent runtime.
CrewAI: unnecessary crew abstraction.
Redis: not needed before queueing bottlenecks exist.
PostgreSQL: defer until pilot customers require multi-user production persistence.
Vector database: not required for deterministic source monitoring.
Kubernetes: not appropriate for solo-founder MVP.
Serverless-first architecture: scheduled source monitoring and evidence storage are simpler on a VPS.
Complex message queue: cron and logs are enough for manual/pilot stage.

## Upgrade Triggers
Move from SQLite to PostgreSQL when there are paying pilot customers, multi-user access, or concurrent writes.
Add Playwright when verified sources require JS rendering.
Add PDF extraction library when selected official sources publish PDF-only documents.
Add dashboard framework only after evidence and brief pipeline are useful.
Add queueing only when source count or run duration exceeds cron simplicity.
Add authentication only when external users access the dashboard.

## Security Rules
No secrets in the Agent OS.
No `.env` files in this folder.
Production credentials belong in environment variables outside documentation.
Validation scripts use Python standard library only.
Packaging excludes reference extracts, backups, .env files, and system junk.
