# Schema Instructions
All JSON must parse.
Schemas use JSON Schema Draft 2020-12.
Use additionalProperties false where appropriate.
Use format date-time for timestamps.
Use format uri for URLs.
Use sha256:[a-f0-9]{64} for hashes.
Keep examples aligned with schemas.
Run python3 tools/validate_json_files.py.
Do not add comments inside JSON.
Do not loosen required evidence fields.
