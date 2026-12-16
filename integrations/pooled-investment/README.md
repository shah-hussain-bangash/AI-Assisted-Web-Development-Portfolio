# Pooled Investment in Dubai · integration handoff

Selected source website: https://pooledinvestmentindubai.com/

The owner supplied this URL and reported that work is still in progress. A separate staging copy, test n8n workflow and test CRM have not been identified. This handoff records a read-only inspection and proposed mapping; it does not establish a connected integration.

## Observed public form · 16 December 2026

The public HTML contains WordPress asset paths and an Elementor form with public form ID `5166235c` on post `20`. These are selectors, not authentication credentials. The form name is `New Form` and its method is POST. Public markup does not establish its configured backend actions or successful message delivery.

| Visible label | Submitted field name | Proposed canonical field |
| --- | --- | --- |
| Name | `form_fields[name]` | `name` |
| Email | `form_fields[email]` | `email` |
| Phone | `form_fields[field_809bbf1]` | `phone` |
| Budget | `form_fields[field_fddfc31]` | `budget_amount` with explicit currency `AED` |
| Area Preference | `form_fields[field_daf24c2]` | `area_preference` |
| Message | `form_fields[message]` | `message` |

All six fields are marked required in the inspected markup. Phone currently uses `type="number"`; on the staging copy, use a telephone/string field so country-code prefixes and leading zeroes can be retained. Budget is a separate numeric field. No request-ID field was observed in the form.

The site's ROI calculator has separate inputs; those must not be mistaken for enquiry fields. No investment or performance claim was verified in this technical inspection.

[Machine-readable mapping](form-mapping.json)

## Required adapter work

The [local six-field JSON bridge](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/fddf5262335fc2c4de9e9b8874a48dcc9769188b/examples/website-enquiry/ELEMENTOR-BRIDGE.md) now implements normalization and retention for this mapping. Local verification passed 17 controlled regression tests and four additional real n8n/Odoo cases. Independent CRM reads confirmed the phone prefix, exact AED budget and Arabic area. The baseline and recovery checks also passed. This is a local JSON endpoint, not an installed WordPress plugin or verified staging connection.

1. Create or identify an approved WordPress staging copy. Isolate its form actions from customer email or other production delivery destinations before any submission test.
2. Give this enquiry form an explicit staging name and confirm its widget/form ID on that copy; IDs can change when a page is cloned or rebuilt.
3. Add a persistent request UUID for repeated unchanged submissions and transport it server-side as `Idempotency-Key`. A new UUID on every retry would defeat retry protection.
4. Map the six fields above through a WordPress server-side adapter to the approved gateway. Store integration credentials on the server, not in page scripts or hidden form fields.
5. Use the implemented six-field schema in the approved staging gateway and verify it from the actual WordPress form. The older three-field rehearsal discarded these additional values; the new local bridge retains them. Phone uses the native CRM phone field; budget/currency and area use labeled description metadata until structured destination fields are confirmed.
6. Choose and verify actual destination CRM fields. No Odoo custom-field names or test workspace have been supplied. Do not silently discard the additional data or assume a placeholder field exists.
7. Run the [staging acceptance plan](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/349523612e52a1566ba63fc9fabddb638478c496/docs/STAGING-ACCEPTANCE.md) against the real staging browser, gateway, test workflow and test CRM. Retain the request ID, workflow fingerprint and independent CRM result.
8. Implement and verify request-bound approval before enabling one approved test-recipient delivery. Provider acceptance and observed delivery are separate results.

## What is already available

The [n8n candidate in PR #1](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/pull/1) provides a tested local/CI request ledger, repeat protection, same-email holds and CRM marker reconciliation. It has separate native-service and controlled-fault evidence. It does not modify WordPress or provide a publicly deployable gateway as supplied.

The proposed connected path is:

```mermaid
flowchart LR
    Form[WordPress staging enquiry form] --> Adapter[Server-side field adapter]
    Adapter --> Gateway[Approved gateway and persistent ledger]
    Gateway --> Workflow[Test n8n CRM-only workflow]
    Workflow --> CRM[Test CRM]
    CRM --> Check[Independent persistence check]
```

## Acceptance status

- Public page and form markup: inspected by GET only.
- Website edits, form submissions, account sign-in and provider messages: not performed.
- Separate staging URL, source access, n8n workflow, CRM workspace, gateway host, approval reviewer and approved recipient: still needed.
- A connected website-to-CRM pass: not claimed.

This WordPress website is a selected integration reference. It has not been added to the ChatGPT Sites catalog or counted toward the reported 276 Sites.
