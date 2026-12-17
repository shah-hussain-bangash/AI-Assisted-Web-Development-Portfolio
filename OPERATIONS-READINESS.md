# Operations readiness · 17 December 2026

This matrix distinguishes observed software behavior from live operational acceptance. Company-site deployment remains pending at the owner's direction; cPanel access is not requested.

| Area | Observed evidence | Remaining acceptance |
| --- | --- | --- |
| Enquiry data and CRM | Merged n8n/Odoo rehearsal retains native record IDs, phone prefixes, exact AED budget and Arabic area text. Independent CRM reads verify persistence. | Actual company WordPress staging submission and confirmed test CRM/gateway targets. |
| Retry coordination | The single-host gateway ledger caches completed results and holds uncertain delivery. Replays and simultaneous requests were tested with synthetic data. | Intended hosting topology, persistent storage and operational ownership. Direct n8n calls bypass the gateway coordinator. |
| Approval | Exact-draft fingerprints, allowlisted recipient aliases, expiry and one-time claims tested. | Authenticated reviewer identity and an actual independent human decision. Fixture identities are not that evidence. |
| Email and acknowledgement loss | One synthetic email captured and independently inspected in disposable Mailpit; injected acknowledgement loss leaves delivery unknown and blocks replay. | Approved external recipient, real provider receipt and observed recipient delivery. SMTP capture is not external delivery. |
| Ledger backup and restore | [PR #30](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/pull/30) adds consistent SQLite snapshots and quarantined offline restores. Seven recovery tests passed locally alongside 27 existing tests. | Private encrypted storage and scheduling, real owner-led recovery acceptance and measured recovery objectives. This does not back up Odoo. |
| Monitoring and recovery ownership | The rehearsal documents held/unknown outcomes and avoids blind resend. | Deployed alerts, response owner, escalation path and a supported recovery procedure. |
| Live deployment | Code and evidence are published on GitHub. | Deployment is intentionally pending. No company-site installation or production release is claimed. |
| Business outcomes | Public inventory, selected interface reviews and reproducible synthetic integration evidence are documented. | An authorized pilot measuring actual usage, review time, failures and delivery outcomes. |

[Hosted recovery and CRM check](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49995166916) passed for candidate `29ca8631acd8637577ac654c3f144f5d56c9276e`, including all 34 enquiry tests and the existing native CRM/SMTP rehearsal. [Recorded verification summary](evidence/2026-12-17/recovery-checks.json). PR #30 was merged on 17 December 2026 at [`0eb84c9`](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/commit/0eb84c99b19f2c2f2d79a05acc0da7cd83496b4f). The merged application files match the reviewed candidate; no live deployment was performed.

## Backup and restore scope

The [merged recovery documentation](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/29ca8631acd8637577ac654c3f144f5d56c9276e/docs/LEDGER-BACKUP-RESTORE.md) explains the commands and limits. The tool uses SQLite's backup API rather than copying only the main file while committed WAL data may exist. It checks integrity, requires the expected backup checksum for restore, and refuses to replace existing files.

A restored ledger is blocked from application startup. Processing requests and unfinished outreach drafts become unknown; accepted receipts stay recorded. An older snapshot can omit work that happened later, so correct states inside that snapshot cannot prove that resending is safe. External reconciliation is required before any future release from quarantine. There is no automatic release command.

Tests use temporary local SQLite databases and controlled transports. No company database, hosting panel, Odoo restore or real recipient is involved. A checksum is not encryption, and passing software tests is not proof of a production recovery exercise.

## Next work that requires external evidence

1. An approved staging setup or a decision to continue keeping deployment pending.
2. A designated authenticated reviewer and approved test-recipient arrangement for connected acceptance.
3. An operating owner and chosen deployment/storage topology for monitoring and recovery.
4. A real pilot before claiming business impact.

No profile-value percentage, production-readiness claim or guaranteed hiring outcome is inferred from this matrix.

