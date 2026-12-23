# Web apps where people change state

Identify the record, allowed roles, authoritative data source, scope and the signal of a completed write. Inspect API contracts before presenting an action. Choose the layout that keeps the evidence needed for the next decision visible. A queue often benefits from a list and detail view. A single correction may need only one focused form.

Trace a single record through the actual lifecycle.

| Moment | What must be observable |
| --- | --- |
| Opening | Distinguish pending data, first use, no matches, denied access and fetch failure. Provide the appropriate next action. |
| Editing | Keep typed input on validation errors. Associate the message with its field. Explain unsaved changes when navigating away. |
| Submitting | Indicate progress and prevent duplicate work. Handle uncertain outcomes by checking the authoritative record before replaying a write. |
| Conflict | Preserve the local edit, surface the changed version and ask before overwriting. |
| Completion | Reflect the confirmed state in both detail and list. Test refresh or reopening against the promised persistence scope. |
| Denial | Check server authorization for the target tenant and record. A disabled control alone cannot prove isolation. Do not attempt access to other live tenants. |

Keep only applicable states. Use fixtures for destructive, permission and network tests. Make mock mode visible and describe what resets on reload. Use a narrow single-pane path that retains selection and restores keyboard focus. Do not shrink a desktop table to illegibility.

For a public-to-private journey specify the exact state allowed to cross sign-in, reject untrusted redirect destinations and revalidate price, availability and access on the server. Test cancellation, stale choices, account switching and a direct link with a fresh session. Keep private data out of public markup and URLs.
