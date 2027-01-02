---
title: "mb-1-fda-c26-app1-wizard-step-fields-extract"
doc-id: "mb-d04acf42"
updated: "2027-01-02"
type: record
aliases: ["mb-d04acf42"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1, onboarding.WizardForm (f-003): what the feature documents say each Mybizz-FDA wizard step shows or sets on the wizard screen

## Passages

### 1. `C:\dev\project-library-global\shared-features\shared-f-004\specification.md` > 1.2 Tabs

Lines 23 to 54. Which Settings tabs exist in mb-1-fda (scope rule 11 turns on a step that sets a Settings value)

~~~~
The order of the table is the order of the tabs. ✔: the product has the tab.

| Key | Tab | Feature | Roles | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|---|
| `business_profile` | Business profile | f-004 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `palette` | Brand palette | f-010 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `hours` | Hours | f-031 | Owner, Manager | ✔ | ✔ | ✔ | |
| `system_currency` | System currency (view) | f-034 | Owner | | ✔ | ✔ | ✔ |
| `storefront_currency` | Storefront currency | f-034 | Owner, Manager | | ✔ | ✔ | ✔ |
| `legal_ack` | Legal acknowledgement (view) | f-026.2 | Owner | ✔ | ✔ | ✔ | ✔ |
| `payment_gateways` | Payment gateways | f-032 | Owner | | ✔ | ✔ | ✔ |
| `invoicing` | Invoicing | f-032 | Owner | | ✔ | ✔ | ✔ |
| `memberships` | Memberships | f-050, f-051 | Owner, Manager | | ✔ | | |
| `stock_locations` | Stock locations | f-039 | Owner, Manager | | ✔ | ✔ | ✔ |
| `selling` | Selling | f-040 | Owner, Manager | | ✔ | ✔ | ✔ |
| `gift_cards` | Gift cards | `mb-4-ecom` f-067 | Owner, Manager | | | | ✔ |
| `shipping` | Shipping | f-042 | Owner | | ✔ | | ✔ |
| `users` | Users and permissions | f-001 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `email` | Email | f-018 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `domain` | Domain | f-018 | Owner | | ✔ | ✔ | ✔ |
| `channels` | Channels and embeds | f-020.1, f-046, f-047 | Owner | ✔ | ✔ | ✔ | ✔ |
| `webchat` | Webchat | f-044 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `approval` | Approval and follow-up | f-049, f-021.1, f-048 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `voice` | Voice | f-045 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `ai` | AI key and spending | f-022.2 | Owner | ✔ | | | |
| `theme` | Theme | f-027 | Owner, Manager | | ✔ | ✔ | ✔ |
| `feature_switches` | Feature switches | f-004 | Owner | | ✔ | ✔ | ✔ |
| `legal_pages` | Legal pages | f-026.1 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `data` | Data | f-008 | Owner | ✔ | ✔ | ✔ | ✔ |
| `plan_billing` | Plan and billing | f-013 | Owner | ✔ | ✔ | ✔ | ✔ |
| `vault` | Vault | f-002 | Owner | ✔ | ✔ | ✔ | ✔ |
| `setup` | Setup | f-003 | Owner | ✔ | ✔ | ✔ | ✔ |
~~~~

### 2. `C:\dev\project-library-global\shared-features\shared-f-006\scope.md` > Languages

Lines 31 to 31. Step language

~~~~
2. The business language (`business_profile.app_language`) is chosen in the setup wizard's `language` step (f-003) and changed on the Settings Business profile tab (f-004). It sets the language of the public website, invoices, quotes, statements and other documents, sample data, and emails to people without an account.
~~~~

### 3. `C:\dev\project-library-global\shared-features\shared-f-004\scope.md` > The business profile

Lines 34 to 34. Step business_profile: the values that make it done

~~~~
9. The business name (2 to 100 characters), contact email (a valid address), phone (E.164), country (ISO 3166-1) and time zone (an IANA zone) are required; the setup wizard's `business_profile` step is done when they are set (f-003).
~~~~

### 4. `C:\dev\project-library-global\shared-features\shared-f-004\screens.md` > 9. User Flows

Lines 284 to 284. Step business_profile: fields used

~~~~
| UF-02 | The wizard's business profile step uses these fields |
~~~~

### 5. `C:\dev\project-library-global\shared-features\shared-f-043\specification.md` > 1.1 The knowledge pack

Lines 31 to 31. Steps tone and services: checks

~~~~
f-043 registers with f-003 `register_step` the checks of the setup steps `tone` (a tone and a signature are saved) and `services` (at least one service has its "from" price).
~~~~

### 6. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > 9. User Flows

Lines 199 to 199. Step services

~~~~
| UF-02 | The wizard's services step |
~~~~

### 7. `C:\dev\project-library-global\shared-features\shared-f-048\specification.md` > 2. Server functions

Lines 73 to 73. Step lead_rules: check

~~~~
Server-only: `receive_inbound`, `draft_enquiry`, `draft_followup`, `send_reply`. f-048 registers the check of the setup step `lead_rules` (f-003 `register_step`): the rules are saved.
~~~~

### 8. `C:\dev\project-library-global\shared-features\shared-f-031\screens.md` > 9. User Flows

Lines 346 to 346. Step team

~~~~
| UF-02 | The wizard's team and calendars step |
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-018\specification.md` > 1.1 Set-up

Lines 22 to 22. Step channels: check

~~~~
f-018 registers with f-003 `register_step` the check of the setup step `channels` (at least one channel is connected).
~~~~

### 10. `C:\dev\project-library-global\shared-features\shared-f-046\scope.md` > Rules

Lines 24 to 24. Step channels: WhatsApp connected in the wizard or Settings

~~~~
2. The Owner connects the client's own number through Meta's Embedded Signup in the setup wizard or Settings → Channels. The client holds its own WhatsApp Business account and pays Meta directly for messages. Where Meta allows it, a number already used in the WhatsApp Business app stays usable in the app at the same time.
~~~~

### 11. `C:\dev\project-library-global\shared-features\shared-f-046\screens.md` > 9. User Flows

Lines 141 to 141. Step channels: WhatsApp form

~~~~
| UF-02 | The wizard's channels step |
~~~~

### 12. `C:\dev\project-library-global\shared-features\shared-f-047\scope.md` > Rules

Lines 23 to 23. Step channels: SMS values entered in the wizard or Settings

~~~~
1. SMS travels through the client's own Android phone and number, running the SMSGate app in its cloud server mode. The Owner enters the SMSGate username, password, signing key and encryption passphrase in the setup wizard or Settings → Channels; each is held in the Vault (f-002).
~~~~

### 13. `C:\dev\project-library-global\shared-features\shared-f-047\specification.md` > 1.1 Connecting the phone (f-047.1)

Lines 17 to 17. Step channels: what the wizard step shows for SMS

~~~~
1. The wizard step and Settings → Channels → SMS (Owner) show the steps to download SMSGate from its maker's GitHub page and install it on the client's Android phone, switch on cloud server mode, set a ping interval of 10 minutes (Settings → Ping; the app sends no ping until one is set) and copy its details, then the notice of rule 7 with "I understand".
~~~~

### 14. `C:\dev\project-library-global\shared-features\shared-f-047\screens.md` > 9. User Flows

Lines 160 to 160. Step channels: SMS form

~~~~
| UF-02 | The wizard's channels step |
~~~~

### 15. `C:\dev\project-library-global\shared-features\shared-f-049\specification.md` > 1.1 Approval modes (f-049.1)

Lines 18 to 18. Step approval: three modes and the pledge text

~~~~
2. The onboarding step `approval` (f-003) shows the three modes and the pledge text; `give_pledge(mode)` (Owner) sets the mode and `business_profile.one_to_one_pledge_at` and `one_to_one_pledge_by` once, and writes the audit row (f-001).
~~~~

### 16. `C:\dev\project-library-global\shared-features\shared-f-049\screens.md` > ApprovalTab

Lines 173 to 173. Step approval: pledge given in the wizard

~~~~
The pledge itself is given once, in the setup wizard. The Follow-ups panel (`card_follow`) and `save_follow_up_settings` are built with the f-021 ticket that builds that function; until then the panel is not shown and `btn_save` saves the other settings.
~~~~

### 17. `C:\dev\project-library-global\shared-features\shared-f-049\screens.md` > 9. User Flows

Lines 280 to 280. Steps approval and follow_up

~~~~
| UF-02 | The wizard's approval and follow-up steps |
~~~~

### 18. `C:\dev\project-library-global\shared-features\shared-f-021\specification.md` > 1.1 Follow-up (f-021.1)

Lines 24 to 24. Step follow_up: check

~~~~
f-021 registers with f-003 `register_step` the check of the setup step `follow_up` (the delay and the maximum attempts are saved).
~~~~

### 19. `C:\dev\project-library-global\shared-features\shared-f-026\specification.md` > 1.3 Legal acknowledgement (f-026.2)

Lines 33 to 33. Step legal: acknowledgement text, data governance statement, one switch

~~~~
1. The onboarding step `legal` (f-003) shows the acknowledgement text, the data governance statement (what Mybizz holds about the business in its management application, f-012, and that the business's operational data stays in its own instance) and one switch. `acknowledge_legal()` (Owner) sets `business_profile.legal_ack_accepted`, `legal_ack_accepted_at`, `data_governance_ack_accepted` and `data_governance_ack_accepted_at` (f-004) once, writes the audit row (f-001) and pushes `legal_acknowledged` with the time to Mgmt (f-012). A second call is refused with `already_acknowledged`.
~~~~

### 20. `C:\dev\project-library-global\shared-features\shared-f-026\screens.md` > LegalAckTab

Lines 489 to 489. Step legal: given in the setup wizard

~~~~
The acknowledgement itself is given in the setup wizard.
~~~~

### 21. `C:\dev\project-library-global\shared-features\shared-f-020\specification.md` > 1.1 The line of code (f-020.1)

Lines 19 to 19. Step website_code: the line returned to the wizard

~~~~
3. `get_website_code()` returns the line for the wizard (f-003 `website_code`), Settings → Channels and Settings → Webchat (f-044).
~~~~

### 22. `C:\dev\project-library-global\shared-features\shared-f-016\screens.md` > 9. User Flows

Lines 565 to 565. Step contact_import: uses ImportForm

~~~~
| UF-02 | The wizard's contact import step uses this form |
~~~~

### 23. `C:\dev\project-library-global\shared-features\shared-f-022\specification.md` > 1.3 The client's own key (f-022.2)

Lines 36 to 36. Step ai_line: key, preset, ceiling, test and privacy instruction

~~~~
1. Settings → AI (f-004 `ai`) holds the key (in the Vault), the preset (`ai_preset`) and the ceiling (`ai_monthly_ceiling`); `test_ai_key` sends one small request and shows the result (f-003 `ai_line`). The wizard step and Settings → AI tell the Owner to set the OpenRouter account's privacy setting to "ZDR only", for Google and for other models, before the key is tested; no request can set it.
~~~~

### 24. `C:\dev\project-library-global\shared-features\shared-f-022\screens.md` > 9. User Flows

Lines 172 to 172. Step ai_line: same as the AI tab

~~~~
| UF-02 | The wizard's AI step sets the same |
~~~~

## No source

- A statement, step by step, of which steps hold their own fields on the wizard screen and which only open a Settings tab Looked in: f-003 scope, specification, screens; every shared-features scope, specification and screens file for wizard, setup step, onboarding step; mb-1-fda user-flows UF-02
- What the storage step shows on the wizard screen Looked in: shared-features search for wizard, setup step, onboarding step: nothing of f-008
