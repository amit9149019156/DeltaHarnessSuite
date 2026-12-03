# primary-normalizer

## Purpose
primary-normalizer keeps the juniper-dev delivery lane predictable. It accepts a request
envelope, normalises the payload, runs the configured stage graph and emits a
result record with timing and error metadata.

## Inputs
- `config/<name>.yaml` defines stages, retry policy and limits.
- `inputs/` holds one JSON request per file (UTF-8, one object per line).

## Required behaviour
1. Reject malformed envelopes with a structured error and a non-zero exit code.
2. Apply retries only for transient transport failures; never retry validation errors.
3. Emit `out/<name>.jsonl` with one result record per input.
4. Honour the deadline from the envelope; abort cleanly when it expires.
5. Never drop an input silently: every request must produce exactly one result.

## Acceptance notes
The implementation is reviewed against the reference fixtures under
`tests/fixtures/`. A submission is accepted when at least the documented
smoke, retry, deadline and malformed-input scenarios are covered and pass.
