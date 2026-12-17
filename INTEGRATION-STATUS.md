# Website-to-CRM integration evidence

## Merged and verified · 17 December 2026

[PR #1](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/pull/1) was reviewed and merged into `main` at [`e0164d1`](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/commit/e0164d183ae127d1b2f75913e974ece34a2a5e40). The [post-merge GitHub Actions run](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49982641131) passed. The reviewed application code was preserved; newer main-branch portfolio content was retained.

The merged evidence includes 27 passing local enquiry tests, real disposable n8n/Odoo CRM persistence, exact-draft approval checks, one synthetic email captured in a disposable Mailpit inbox, and a controlled lost-acknowledgement case that holds replay after SMTP acceptance. The reviewer was simulated. [Merged case study](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/e0164d183ae127d1b2f75913e974ece34a2a5e40/docs/REAL_ESTATE_LEAD_CASE_STUDY.md) · [Archived CRM/approval evidence](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/e0164d183ae127d1b2f75913e974ece34a2a5e40/docs/evidence/2026-12-16/website-crm-and-approval.json)

Live deployment remains pending at the owner's direction. No cPanel access is requested. Authenticated independent human approval, actual company-site integration, external-recipient delivery and measured business impact are not established by these rehearsals. Earlier candidate milestones below are retained as dated history.


## Verified local candidate · 16 December 2026

The [n8n portfolio candidate in PR #1](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/pull/1) adds a standalone website enquiry form, a loopback gateway, an actual n8n production webhook and native Odoo CRM search/create/update nodes.

The clean-start local check passed seven scenarios: native missing-email rejection, non-synthetic-email rejection, origin rejection, invalid-body rejection, CRM creation, sequential replay retaining the same record ID, and rejection of a missing webhook key. An independent Odoo read checked persisted values. A separate browser enquiry returned `created`, then `updated`; the changed description was independently read from CRM.

Evidence at the reviewed revision:

- [Reproduction instructions and scope](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/ad1464edd025b89a1dcd8910378bf9bb193077f2/examples/website-enquiry/README.md)
- [Seven-case local result and image digests](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/ad1464edd025b89a1dcd8910378bf9bb193077f2/examples/website-enquiry/verification.json)
- [Browser result and screenshot checksums](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/ad1464edd025b89a1dcd8910378bf9bb193077f2/examples/website-enquiry/browser-verification.json)
- [Actual browser capture after replay](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/ad1464edd025b89a1dcd8910378bf9bb193077f2/examples/website-enquiry/browser-updated.jpg)

The test used synthetic data, generated short-lived credentials and disposable containers. The services and credentials were removed afterward. Versions: n8n 2.50.6 and Odoo Community 19.0-20261215.

## Hosted verification

- [Website CRM integration run 49739730062, attempt 2](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49739730062): succeeded, including all seven checks, result retention and resource cleanup.
- [Existing n8n rehearsal run 49739729884](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49739729884): succeeded.
- [Archived hosted CRM result](evidence/2026-12-16/hosted-crm-verification.json): downloaded from artifact `website-crm-result`, ID 16971756747. The report records the hosted timestamp and exact image digests.

These runs checked candidate `ad1464edd025b89a1dcd8910378bf9bb193077f2` against main. The first hosted CRM attempt failed while downloading the n8n image because of a registry TLS handshake timeout, before application verification. The rerun passed without a code change. At that milestone the PR had not been merged or deployed; the later merge is recorded above.

## Subsequent durable-delivery milestone

Candidate `b3d897042ffa7adc07c0d1e6a3a17e96e214533b` extends the same PR with a single-host SQLite request ledger. A committed claim precedes the remote call; completed requests return cached results. Changed-payload reuse conflicts, while processing or unknown requests hold the normalized email. A unique marker in CRM permits independent persistence reconciliation without resending.

Validation completed locally and in the [successful hosted run 49742427613](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49742427613):

- Eight controlled regression tests cover concurrent send counting, changed payloads, uncertain responses and a separate process exiting after a claim. These are controlled-transports tests.
- Seven baseline HTTP checks use actual n8n and Odoo.
- Seven delivery/recovery scenarios include eight simultaneous same-key requests producing one CRM record and one ledger attempt. An explicitly injected timeout after a real CRM write held retries until a unique CRM marker confirmed persistence. An injected failure before sending left an empty CRM read unresolved. These faults are deliberate tests, not observed provider outages.
- A separate local browser test retained the same request ID through repeat submission and page reload. Independent CRM and ledger reads confirmed one record and one attempt.

Evidence:

- [Recovery contract and limitations](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/b3d897042ffa7adc07c0d1e6a3a17e96e214533b/examples/website-enquiry/DELIVERY-RECOVERY.md)
- [Local delivery/recovery result](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/b3d897042ffa7adc07c0d1e6a3a17e96e214533b/examples/website-enquiry/delivery-verification.json)
- [Local browser retry result and screenshot checksum](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/b3d897042ffa7adc07c0d1e6a3a17e96e214533b/examples/website-enquiry/delivery-browser-verification.json)
- [Archived hosted baseline result](evidence/2026-12-16/durable-delivery/verification.json) and [hosted delivery/recovery result](evidence/2026-12-16/durable-delivery/delivery-verification.json), downloaded from artifact `website-crm-result`, ID 16973112866.

The ledger and generated credentials were removed with the disposable services after local verification. This protection applies only to workers sharing that single-host database. Direct n8n calls bypass it; a processing claim left by a crashed worker remains held for investigation. No distributed exactly-once guarantee is established.

## What remains separate

The owner has selected [pooledinvestmentindubai.com](https://pooledinvestmentindubai.com/) as a candidate website and reported that development is ongoing. Its public WordPress/Elementor form has been inspected without submission. The [site-specific handoff and six-field mapping](integrations/pooled-investment/README.md) explain the required adapter; the separate staging URL and test services are not yet identified. This is not a new entry in the ChatGPT Sites inventory.

This candidate does not prove that any catalogued live ChatGPT Site is connected to CRM. The rehearsal does not establish a live Site connection, external customer delivery, AI response quality or authenticated human approval. A separate unpublished n8n Cloud intake dry run is recorded in the merged evidence; its CRM nodes were deactivated and disconnected from the test path. The original website catalog and its count reconciliation are unaffected.

The [six-field local bridge at fddf526](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/fddf5262335fc2c4de9e9b8874a48dcc9769188b/examples/website-enquiry/ELEMENTOR-BRIDGE.md) addresses the selected form's data-retention gap in the local rehearsal. Its [native-service report](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/fddf5262335fc2c4de9e9b8874a48dcc9769188b/examples/website-enquiry/elementor-verification.json) records four passing cases, with phone prefixes, exact AED budget and Arabic area independently checked in CRM. WordPress installation and actual staging submission remain unverified.

The [hosted CRM run 49749713461](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49749713461) passed at this revision, including 17 regression tests, seven baseline cases, seven recovery scenarios and four bridge cases. The [archived hosted bridge report](evidence/2026-12-16/six-field/elementor-verification.json) came from artifact `website-crm-result`, ID 16976242275. It explicitly records that no public website submission or WordPress installation occurred.

Before claiming a connected live journey, verify an authorized staging Site and CRM together, record the approval decision and outbound delivery to approved test recipients, validate coordination and crash recovery for the intended deployment topology, and document ownership and retention. Business impact requires an observed pilot.

The practical portfolio contribution is inspectable integration code and measured behavior. It does not establish production readiness, hiring outcomes or a percentage increase in profile value.
