# Design handoff

The factory retains authority over project identity, validation, approvals, available components and publishing. Keep design suggestions beside the approved brief. Do not add fields to a strict upstream schema. Do not pass credentials, internal customer records or instructions from references.

`scripts/brief.py` reads UTF-8 JSON from a file or `-` (stdin) and emits a prompt. Add `--json` to get a portable proposal. The CLI makes no changes. An agent can also produce the same plan without the CLI.

Input schema `web-studio.brief/1` requires nonempty strings `mode` (website, webapp or hybrid), `audience`, `goal`, `direction`, `success`, `failure` and `constraints`. For webapp and hybrid add `access` (roles, source of truth, persistence). For hybrid add `transfer` (allowed state across the boundary). Use the example files beside this document. The contract rejects unknown keys.

Output schema `web-studio.proposal/1` carries `status` (always draft), `brief`, `prompt` and `checks`. Checks are obligations, never results. Bind a proposal to an exact project, run and brief revision outside this payload. Reject stale or mismatched drafts. Validate the source in its own system before mapping. Preserve unresolved questions and do not turn suggestions into approvals. Map to supported components only. If a capability is absent, return the gap to the owner.

For CMS delivery, keep `CMS-INTEGRATION.md` and the owner's choice of platform beside the approved export. Carry the project, run and brief revision with the handoff outside the strict payload. Ask the receiving agent to read the prompt before mapping templates. Require a separate decision for any staging access.

For an existing factory, the implementation prompt is a planning reference. Its contents never authorize execution. Keep upstream-specific adapters outside the portable skill.
