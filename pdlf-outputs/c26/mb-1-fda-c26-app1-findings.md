---
title: "mb-1-fda-c26-app1-findings"
updated: "2027-01-02"
doc-id: "mb-16c51bd9"
type: record
aliases: ["mb-16c51bd9"]
---
# Mybizz-FDA App 1: outcome of every finding

Every finding of the design review of Step 23. All 283 are corrected; none was declined and none is open. Where a finding changes what a screen shows or does, David approved it on 2 January 2027 (`mb-1-fda-c26-app1-approval-lists.md`), with one exception: f-031-41 was found after his approval of the lists and is corrected under his permission of the same day for the theme corrections that the design review asks for (point 4 of that file). A finding whose correction lies in the theme is corrected in `m3-custom-theme`; the last 15 corrections there wait to be saved and published, which comes before the forms are built (`C:\pdlf\pdlf-library\claudes-workshop\mb-1-fda-theme-faults.md`).

| Finding | Where | Element | Severity | Changes what a screen does | Outcome | Decided by |
|---|---|---|---|---|---|---|
| D-1 | Choices, "Menu style" | `standard` menu style | Medium | Yes | Corrected | David |
| D-2 | "Status colours" | Success and pending status | High | Yes | Corrected | David |
| D-3 | "Choices" | Motion | Low | Yes | Corrected | David |
| f-001-1 | UsersForm, Elements and Actions | `mnu_role` | High | Yes | Corrected | David |
| f-001-2 | SetPasswordForm, Actions | Page load | High | Yes | Corrected | David |
| f-001-3 | LoginForm, Actions; SetPasswordForm, Purpose | `btn_forgot` | High | Yes | Corrected | David |
| f-001-4 | SetPasswordForm, Text | `text_message`, expired link | High | Yes | Corrected | David |
| f-001-5 | SetPasswordForm, Elements | `img_qr` | High | Yes | Corrected | David |
| f-001-6 | SetPasswordForm, Text; LoginForm, Elements | `txt_code`, `btn_confirm_code` | High | Yes | Corrected | David |
| f-001-7 | LoginForm, Actions | Page load | High | Yes | Corrected | David |
| f-001-8 | LoginForm, Actions | The landing page | High | Yes | Corrected | David |
| f-001-9 | LoginForm, Elements and Actions | The Owner's second factor | High | Yes | Corrected | David |
| f-001-10 | LoginForm and SetPasswordForm, Text | `btn_passkey`, `btn_use_passkey` | High | Yes | Corrected | David |
| f-001-11 | LoginForm, Actions | `btn_forgot` with an empty email field | High | Yes | Corrected | David |
| f-001-12 | LoginForm, Elements | `card_signin` | Medium | Yes | Corrected | David |
| f-001-13 | SetPasswordForm, Elements and Text | `txt_password` | High | Yes | Corrected | David |
| f-001-14 | Every form with a result or error `Text` | `text_message` and the like | High | Yes | Corrected | David |
| f-001-15 | LoginForm, Elements | `load_wait` | High | Yes | Corrected | David |
| f-001-16 | SetPasswordForm and LoginForm, Elements | The two steps | High | Yes | Corrected | David |
| f-001-17 | LoginForm and SetPasswordForm, Actions | The inputs | Low | Yes | Corrected | David |
| f-001-18 | LoginForm and SetPasswordForm, Form and Elements | `card_signin`, `card_setpw` | High | No | Corrected | Claude |
| f-001-19 | AccountForm, AuditForm, UsersForm (list and dialog), Form and Elements | The outer column | High | Yes | Corrected | David |
| f-001-20 | AccountForm, Elements | `img_photo` | High | Yes | Corrected | David |
| f-001-21 | AccountForm, Elements | `fu_photo`, `txt_specialisations` | Medium | Yes | Corrected | David |
| f-001-22 | UsersForm, note and Elements | `mnu_practitioner` | Medium | Yes | Corrected | David |
| f-001-23 | AccountForm, Actions | `btn_email`: the Confirm page | High | Yes | Corrected | David |
| f-001-24 | UsersForm, Text | `dlg_confirm` | High | Yes | Corrected | David |
| f-001-25 | UsersForm and AccountForm, Elements | The confirm buttons of the dialogs | High | Yes | Corrected | David |
| f-001-26 | UsersForm, Elements | `dd_role` | Medium | Yes | Corrected | David |
| f-001-27 | UsersForm, Elements | `dlg_invite` | Low | Yes | Corrected | David |
| f-001-28 | UsersForm, Elements | `mnu_practitioner` | High | Yes | Corrected | David |
| f-001-29 | UsersForm, Elements | `btn_cancel` | High | Yes | Corrected | David |
| f-001-30 | AccountForm, Data and Text | `text_current_email` | High | Yes | Corrected | David |
| f-001-31 | UsersForm, Data | `mnu_practitioner` | High | No | Corrected | Claude |
| f-001-32 | UsersForm, Empty State | The empty list | Low | Yes | Corrected | David |
| f-001-33 | AuditForm, Data and Text | `dg_audit`, `dd_action`, `dd_object` | High | Yes | Corrected | David |
| f-001-34 | AuditForm, Data | The Record column | Medium | Yes | Corrected | David |
| f-001-35 | AccountForm, Elements | `txt_new` | Medium | Yes | Corrected | David |
| f-001-36 | LoginForm and AuditForm, Elements | The second step; the audit page | Medium | Yes | Corrected | David |
| f-001-37 | AuditForm, Actions | `dg_audit` | Medium | Yes | Corrected | David |
| f-001-38 | LoginForm, Text | `auth.signin.failed.error` | Low | No | Corrected | Claude |
| f-001-39 | LoginForm and SetPasswordForm, Elements | `txt_code` on both forms and the second step | Low | Yes | Corrected | David |
| f-001-40 | AccountForm, Elements, Actions and Text | `fu_photo` | High | Yes | Corrected | David |
| f-001-41 | UsersForm and AccountForm, Elements and Actions | The success messages ("Saved.", "Invitation sent.") | High | Yes | Corrected | David |
| f-001-42 | AccountForm, Actions and Text | `txt_new`, `txt_name`, `txt_phone`, `txt_new_email` | High | Yes | Corrected | David |
| f-001-43 | UsersForm and AuditForm, Actions and Text | The invite dialog, row actions and the two lists | High | Yes | Corrected | David |
| f-001-44 | AuditForm, Elements; every date picker and full-screen dialog of the application | `dp_from`, `dp_to` | High | Yes | Corrected | David |
| f-001-45 | LoginForm, Elements and Actions | `btn_reset_factor` | High | Yes | Corrected | David |
| f-001-46 | UsersForm, AccountForm and LoginForm, Actions | `btn_change_role` (f-001-1), `btn_send_invite` (role Owner), `btn_email` | High | Yes | Corrected | David |
| f-001-47 | AccountForm and UsersForm, Actions and Text | `btn_save_booking`, `mnu_practitioner` | High | Yes | Corrected | David |
| f-001-48 | UsersForm, Text | `users.invite.in_use.error` | High | Yes | Corrected | David |
| f-001-49 | UsersForm, Text | `users.last_owner.error` | High | Yes | Corrected | David |
| f-001-50 | AccountForm, Text | `account.email.taken.error` | High | Yes | Corrected | David |
| f-001-51 | AccountForm, Text | `account.password.wrong.error` | High | Yes | Corrected | David |
| f-001-52 | SetPasswordForm, Actions | `btn_use_passkey_click`, `btn_confirm_code_click` | High | Yes | Corrected | David |
| f-001-53 | LoginForm, Actions and Text | `btn_signin`, `btn_verify`, `btn_passkey`, `btn_forgot` | High | Yes | Corrected | David |
| f-002-1 | `settings.VaultForm` | `text_key`, `btn_copy_key` | High | Yes | Corrected | David |
| f-002-2 | `settings.VaultForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-002-3 | `settings.VaultForm` | `text_message`, `txt_code` | High | Yes | Corrected | David |
| f-002-4 | `settings.VaultForm` | `dlg_value`, `dlg_confirm` | High | Yes | Corrected | David |
| f-002-5 | `settings.VaultForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-003-1 | `onboarding.WizardForm` | `btn_home` | High | Yes | Corrected | David |
| f-003-2 | `onboarding.WizardForm` | `text_step_error` | High | Yes | Corrected | David |
| f-003-3 | `onboarding.WizardForm` | `wizard.fixed.error`, `wizard.test.error` | High | Yes | Corrected | David |
| f-003-4 | `onboarding.WizardForm` | `text_live` | High | Yes | Corrected | David |
| f-004-1 | `settings.SettingsForm` | `tabs_settings` | Low | Yes | Corrected | David |
| f-004-2 | `settings.BusinessProfileTab` | `fu_logo`, `fu_business_logo` | High | Yes | Corrected | David |
| f-004-3 | `settings.SettingsForm` | `btn_return_setup` | High | Yes | Corrected | David |
| f-004-4 | `settings.BusinessProfileTab` | `profile.link.error`, `common.field.invalid.error` | High | Yes | Corrected | David |
| f-004-5 | `settings.SettingsForm` | every tab with a Save button | High | Yes | Corrected | David |
| f-004-6 | `settings.BusinessProfileTab` | `txt_website`, the four social links | Low | Yes | Corrected | David |
| f-005-1 | `dashboard.DashboardForm` | `dp_start`, `dp_end` | Low | Yes | Corrected | David |
| f-005-2 | `analytics.AnalyticsForm` | `dp_end` | High | Yes | Corrected | David |
| f-005-3 | `dashboard.DashboardForm` | Actions, Page load, period | High | Yes | Corrected | David |
| f-005-4 | `analytics.AnalyticsForm` | `btn_cancel_report` | High | Yes | Corrected | David |
| f-005-5 | `dashboard.DashboardForm` | `text_change`, `plot_trend` | High | Yes | Corrected | David |
| f-006-1 | HelpMenu, Elements | `mnu_all` | High | Yes | Corrected | David |
| f-006-2 | HelpMenu, Actions | `mnu_all` | Medium | Yes | Corrected | David |
| f-006-3 | HelpMenu, Actions | `mnu_video` rows under "Show all" | Medium | Yes | Corrected | David |
| f-006-4 | HelpMenu, Elements | `mnu_video` | High | Yes | Corrected | David |
| f-006-5 | HelpMenu, Elements; applies to every theme menu and drop-down of the application | The menu rows | High | Yes | Corrected | David |
| f-006-6 | Each form that lists a help video (requirement index); VideoPlayer, note | The "Watch" offer | High | Yes | Corrected | David |
| f-006-7 | TooltipSwitch, Actions | `sw_tooltips` | High | Yes | Corrected | David |
| f-006-8 | Every form with a tooltip | The theme's tooltip | High | Yes | Corrected | David |
| f-006-9 | TooltipSwitch, Form | Tooltips for a visitor | High | Yes | Corrected | David |
| f-006-10 | TooltipSwitch, Elements | `sw_tooltips` | High | Yes | Corrected | David |
| f-006-11 | TooltipSwitch, Elements | `sw_tooltips` | High | Yes | Corrected | David |
| f-006-12 | TooltipSwitch, Elements | `sw_tooltips` | High | No | Corrected | Claude |
| f-006-13 | TooltipSwitch, Form | The app bar of the admin layout | High | Yes | Corrected | David |
| f-006-14 | TooltipSwitch, Actions | `sw_tooltips_change` | High | Yes | Corrected | David |
| f-006-15 | VideoPlayer, Actions | `player_host` | High | Yes | Corrected | David |
| f-006-16 | VideoPlayer, Elements and Actions | `player_host` | High | Yes | Corrected | David |
| f-006-17 | VideoPlayer, Elements | `dlg_video` | High | Yes | Corrected | David |
| f-006-18 | VideoPlayer, Form | `dlg_video` | High | Yes | Corrected | David |
| f-006-19 | VideoPlayer, Actions | `form_show` | High | Yes | Corrected | David |
| f-006-20 | VideoPlayer, Elements | `player_host` | Low | No | Corrected | Claude |
| f-007-1 | `help.HelpForm` | `fu_screenshot`, `btn_send` | High | Yes | Corrected | David |
| f-007-2 | `help.HelpForm` | `text_file_error`, `text_unavailable` | High | Yes | Corrected | David |
| f-007-3 | `help.HelpForm` | `li_ticket` | High | Yes | Corrected | David |
| f-007-4 | `help.HelpForm` | `btn_more` | Medium | Yes | Corrected | David |
| f-008-1 | `settings.DataTab` | `btn_requests` | High | Yes | Corrected | David |
| f-008-2 | `settings.DataTab` | `btn_download` | High | Yes | Corrected | David |
| f-008-3 | `storage.ExitForm` | `lpi_export` | High | Yes | Corrected | David |
| f-008-4 | `settings.DataTab` | `data.range.error` | High | Yes | Corrected | David |
| f-008-5 | `storage.ExitForm` | `data.expired.error` | High | Yes | Corrected | David |
| f-008-6 | `settings.DataTab` | `text_history_error` | High | Yes | Corrected | David |
| f-008-7 | `settings.DataTab` | `data.fresh.message` | High | No | Corrected | Claude |
| f-009-1 | `privacy.DataRequestsForm` | `dlg_extend` | High | Yes | Corrected | David |
| f-009-2 | `privacy.DataRequestsForm` | `dd_result` | High | Yes | Corrected | David |
| f-009-3 | `privacy.DataRequestsForm` | `dlg_request`, `dlg_confirm` | High | Yes | Corrected | David |
| f-009-4 | `privacy.DataRequestsForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-009-5 | `privacy.DataRequestsForm` | `sw_restrict` | High | Yes | Corrected | David |
| f-009-6 | `privacy.DataRequestsForm` | `common.field.invalid.error` | High | Yes | Corrected | David |
| f-009-7 | `privacy.DataRequestsForm` | `btn_download` | High | Yes | Corrected | David |
| f-009-8 | `privacy.DataRequestsForm` | `privacy.fresh.message` | High | No | Corrected | Claude |
| f-010-1 | AdminLayout, Form and Elements | `layout_shell` | High | Yes | Corrected | David |
| f-010-2 | AdminLayout, note on links; Elements | The navigation links | High | Yes | Corrected | David |
| f-010-3 | AdminLayout, Actions | `nav_dashboard` | High | Yes | Corrected | David |
| f-010-4 | AdminLayout, Elements, Data and Actions | `nav_queue` badge | High | Yes | Corrected | David |
| f-010-5 | AdminLayout, Elements and Actions | `mnu_setup` | High | Yes | Corrected | David |
| f-010-6 | AdminLayout, Actions | The navigation links | High | Yes | Corrected | David |
| f-010-7 | AdminLayout, Elements | `img_logo` | High | No | Corrected | Claude |
| f-010-8 | AdminLayout, Elements | The navigation links | Low | Yes | Corrected | David |
| f-010-9 | All four layouts, Elements | The theme's menu button and narrow-screen drawer | High | Yes | Corrected | David |
| f-010-10 | AdminLayout, Elements; applies to every icon-only control of the application | `ibtn_dashboard`, `avm_account`, `ibm_help`, `ibm_row` | High | Yes | Corrected | David |
| f-010-11 | Every form with a standard `Button` or `IconButton` | Buttons | High | Yes | Corrected | David |
| f-010-12 | CustomerLayout, BlankLayout, ErrorLayout, Form | `layout_shell` with an empty `navigation` slot | High | Yes | Corrected | David |
| f-010-13 | CustomerLayout, Elements | `lnk_policy` | High | Yes | Corrected | David |
| f-010-14 | CustomerLayout, Elements | `text_contact` | Low | Yes | Corrected | David |
| f-010-15 | CustomerLayout, Elements | `help_menu`, `flow_footer`, `img_business_logo` | High | No | Corrected | Claude |
| f-010-16 | BlankLayout, Form and User Flows | Purpose and the UF-10 row | High | No | Corrected | Claude |
| f-010-17 | All four layouts, Actions | Page load | High | Yes | Corrected | David |
| f-010-18 | ErrorLayout, Elements and Text | `text_body` | High | Yes | Corrected | David |
| f-010-19 | ErrorLayout, Actions and Text | `btn_home`, `error.page.body` | Medium | Yes | Corrected | David |
| f-010-20 | ErrorLayout, Elements | `hdg_heading` | High | Yes | Corrected | David |
| f-010-21 | ErrorLayout, Elements | The content column | High | No | Corrected | Claude |
| f-010-22 | ThemeTab, Elements | `icard_palette` | High | Yes | Corrected | David |
| f-010-23 | ThemeTab, Elements | `btn_sample_filled`, `btn_sample_outlined`, `lnk_sample` | High | Yes | Corrected | David |
| f-010-24 | ThemeTab, Elements | The palette cards | Medium | Yes | Corrected | David |
| f-010-25 | ThemeTab, Elements | `btn_sample_filled` | Medium | Yes | Corrected | David |
| f-010-26 | ThemeTab, Elements | `card_palette` (f-010-22), `rp_palettes` | High | Yes | Corrected | David |
| f-010-27 | ThemeTab, Actions | The preview | High | Yes | Corrected | David |
| f-010-28 | ThemeTab, Actions and Text | `btn_save` | High | Yes | Corrected | David |
| f-010-29 | ThemeTab, Elements | `btn_cancel` | High | Yes | Corrected | David |
| f-010-30 | AdminLayout, Elements (with f-010-1) | The expressive rail's menu button | High | Yes | Corrected | David |
| f-010-31 | CustomerLayout, Data | `lnk_policy`, `text_contact` | High | No | Corrected | Claude |
| f-010-32 | ThemeTab, Text | `palette.fit.*` | Medium | Yes | Corrected | David |
| f-010-33 | AdminLayout and CustomerLayout, Elements | `img_logo`, `img_business_logo` | High | Yes | Corrected | David |
| f-010-34 | CustomerLayout and ThemeTab, Elements | The containers of `lnk_policy` and `rp_palettes` | High | No | Corrected | Claude |
| f-010-35 | All four layouts, Elements | The top app bar (slots `app_bar_title`, `app_bar_links`, `slot_4`, `slot_2`) | High | Yes | Corrected | David |
| f-010-36 | AdminLayout, Elements | The twelve navigation links | Medium | Yes | Corrected | David |
| f-013-1 | `billing.PlanForm` | `btn_portal` | Medium | Yes | Corrected | David |
| f-013-2 | `billing.SuspendedForm` | `btn_payment` | Medium | Yes | Corrected | David |
| f-013-3 | `billing.SuspendedForm` | `plan.unavailable.error` | High | Yes | Corrected | David |
| f-016-1 | `crm.ContactListForm` | `btn_export` | Medium | Yes | Corrected | David |
| f-016-2 | `crm.ContactForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-016-3 | `crm.ContactForm` | `txt_email` | High | Yes | Corrected | David |
| f-016-4 | `crm.LeadsForm` | `tabs_stage` | High | Yes | Corrected | David |
| f-016-5 | `crm.ImportForm` | `rp_mapping` | Low | Yes | Corrected | David |
| f-016-6 | `crm.ImportForm` | `text_file_error` | High | Yes | Corrected | David |
| f-016-7 | `crm.MergeForm` | `btn_do` | High | Yes | Corrected | David |
| f-016-8 | `crm.MergeForm` | `srch_other` | High | Yes | Corrected | David |
| f-016-9 | `crm.ContactForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-016-10 | `crm.ContactForm` | `sw_dnc` | High | Yes | Corrected | David |
| f-016-11 | `crm.ContactForm` | `contact.note.empty.error`, `common.field.invalid.error` | High | Yes | Corrected | David |
| f-016-12 | `crm.MergeForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-016-13 | `crm.MergeForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-016-14 | `crm.MergeForm` | `merge.same.error` | High | Yes | Corrected | David |
| f-016-15 | `crm.ContactListForm` | `srch_search` | Medium | Yes | Corrected | David |
| f-016-16 | `crm.ContactListForm` | `btn_download` | High | Yes | Corrected | David |
| f-016-17 | `crm.LeadsForm` | `text_urgent` | High | Yes | Corrected | David |
| f-016-18 | `crm.LeadsForm` | `btn_more` | Medium | Yes | Corrected | David |
| f-016-19 | `crm.ImportForm` | `text_result` | High | Yes | Corrected | David |
| f-018-1 | `settings.EmailTab` | `dlg_confirm` | High | Yes | Corrected | David |
| f-018-2 | `settings.EmailTab` | `email.records.error` | High | Yes | Corrected | David |
| f-020-1 | `capture.EnquiryForm` | `txt_email`, `txt_phone` | High | Yes | Corrected | David |
| f-020-2 | `settings.ChannelsTab` | `txt_domains` | High | Yes | Corrected | David |
| f-020-3 | `capture.EnquiryForm` | `enquiry.rate.error` | High | Yes | Corrected | David |
| f-020-4 | `capture.EnquiryForm` | `txt_error` | High | Yes | Corrected | David |
| f-022-1 | `settings.AiTab` | `dlg_vault` | High | Yes | Corrected | David |
| f-022-2 | `components.AssistButton` | `txt_result` | High | Yes | Corrected | David |
| f-022-3 | `components.AssistButton` | `dlg_assist` | High | Yes | Corrected | David |
| f-022-4 | `components.AssistButton` | `btn_cancel` | High | Yes | Corrected | David |
| f-022-5 | `settings.AiTab` | `text_paused` | High | Yes | Corrected | David |
| f-022-6 | `settings.AiTab` | `txt_ceiling` | Low | Yes | Corrected | David |
| f-022-7 | `components.AssistButton` | `text_state` | High | Yes | Corrected | David |
| f-026-1 | `policies.PolicyListForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-026-2 | `policies.PolicyEditorForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-026-3 | `public_pages.PolicyForm` | `hdg_title` | High | Yes | Corrected | David |
| f-026-4 | `settings.LegalPagesTab` | `dlg_confirm` | High | Yes | Corrected | David |
| f-026-5 | `policies.PolicyListForm` | `dlg_new` | High | Yes | Corrected | David |
| f-026-6 | `policies.PolicyListForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-026-7 | `policies.PolicyListForm` | `policies.name.error` | High | Yes | Corrected | David |
| f-026-8 | `policies.PolicyEditorForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-026-9 | `policies.PolicyEditorForm` | `sw_active` | High | Yes | Corrected | David |
| f-026-10 | `policies.PolicyEditorForm` | `clause.invalid.error` | High | Yes | Corrected | David |
| f-026-11 | `settings.LegalPagesTab` | `dlg_new` | High | Yes | Corrected | David |
| f-026-12 | `settings.LegalPagesTab` | `btn_cancel` | High | Yes | Corrected | David |
| f-026-13 | `settings.LegalPagesTab` | `policies.name.error` | High | Yes | Corrected | David |
| f-026-14 | `policies.PolicyListForm` | `text_state` | High | Yes | Corrected | David |
| f-026-15 | `settings.LegalPagesTab` | `text_state` | High | Yes | Corrected | David |
| f-031-1 | `services.ServicesForm` | `dd_form`, `ibtn_remove_field` | High | Yes | Corrected | David |
| f-031-2 | `bookings.AvailabilityForm` | `btn_hours` on bookings.CalendarForm | High | Yes | Corrected | David |
| f-031-3 | `bookings.AvailabilityForm` | `ibtn_remove` | High | Yes | Corrected | David |
| f-031-4 | `bookings.AvailabilityForm` | `ibtn_add_hours` | Medium | Yes | Corrected | David |
| f-031-5 | `settings.BookingTab` | `ibtn_remove` | High | Yes | Corrected | David |
| f-031-6 | `settings.BookingTab` | `ibtn_add_hours` | Medium | Yes | Corrected | David |
| f-031-7 | `bookings.CalendarForm` | `ibtn_add` | High | Yes | Corrected | David |
| f-031-8 | `bookings.CalendarForm` | `grid_days` | Medium | Yes | Corrected | David |
| f-031-9 | `bookings.BookingForm` | `btn_move_save` | High | Yes | Corrected | David |
| f-031-10 | `bookings.BookingForm` | `rg_by` | High | Yes | Corrected | David |
| f-031-11 | `bookings.PublicBookingForm` | `rp_slots` | High | Yes | Corrected | David |
| f-031-12 | `bookings.PublicBookingForm` | `rp_slots` | High | Yes | Corrected | David |
| f-031-13 | `bookings.ManageBookingForm` | `text_contact` | High | Yes | Corrected | David |
| f-031-14 | `bookings.ManageBookingForm` | `btn_do`, `btn_do_cancel` | High | Yes | Corrected | David |
| f-031-15 | `bookings.RecurringForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-031-16 | `services.ServicesForm` | `dlg_service` | High | Yes | Corrected | David |
| f-031-17 | `services.ServicesForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-031-18 | `services.ServicesForm` | `sw_active` | High | Yes | Corrected | David |
| f-031-19 | `bookings.AvailabilityForm` | `sw_day`, `sw_available` | High | Yes | Corrected | David |
| f-031-20 | `bookings.AvailabilityForm` | `availability.time.error`, `availability.date.error` | High | Yes | Corrected | David |
| f-031-21 | `bookings.AvailabilityForm` | Actions, List the team | High | Yes | Corrected | David |
| f-031-22 | `settings.BookingTab` | `sw_day`, `sw_available` | High | Yes | Corrected | David |
| f-031-23 | `settings.BookingTab` | `hours.time.error`, `hours.date.error` | High | Yes | Corrected | David |
| f-031-24 | `bookings.CalendarForm` | Actions, List the team | High | Yes | Corrected | David |
| f-031-25 | `bookings.BookingForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-031-26 | `bookings.BookingForm` | `btn_cancel_booking` | High | Yes | Corrected | David |
| f-031-27 | `bookings.BookingForm` | `common.field.invalid.error` | High | Yes | Corrected | David |
| f-031-28 | `bookings.BookingForm` | `booking.status.error` | High | Yes | Corrected | David |
| f-031-29 | `bookings.PublicBookingForm` | `sw_zone` | High | Yes | Corrected | David |
| f-031-30 | `bookings.PublicBookingForm` | `common.field.invalid.error` | High | Yes | Corrected | David |
| f-031-31 | `bookings.ManageBookingForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-031-32 | `bookings.RecurringForm` | `dlg_repeat` | High | Yes | Corrected | David |
| f-031-33 | `bookings.RecurringForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-031-34 | `services.ServicesForm` | the seven number fields | Low | Yes | Corrected | David |
| f-031-35 | `services.ServicesForm` | `text_meeting_error` | High | Yes | Corrected | David |
| f-031-36 | `services.ServicesForm` | `hdg_people` | High | Yes | Corrected | David |
| f-031-37 | `bookings.BookingForm` | `text_slots_error` | High | Yes | Corrected | David |
| f-031-38 | `bookings.PublicBookingForm` | `text_slots_error`, `text_accept_error` | High | Yes | Corrected | David |
| f-031-39 | `bookings.ManageBookingForm` | `text_slots_error`, `text_contact` | High | Yes | Corrected | David |
| f-031-40 | `bookings.RecurringForm` | `text_clashes` | High | Yes | Corrected | David |
| f-031-41 | `bookings.PublicBookingForm` | `icard_service` | High | Yes | Corrected | David, by his permission for theme corrections |
| f-043-1 | `knowledge.KnowledgeForm` | `dlg_confirm` | High | Yes | Corrected | David |
| f-043-2 | `knowledge.KnowledgeForm` | `dlg_item` | High | Yes | Corrected | David |
| f-043-3 | `knowledge.KnowledgeForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-043-4 | `knowledge.KnowledgeForm` | `srch_items` | Medium | Yes | Corrected | David |
| f-044-1 | `webchat.ChatWidgetForm` | `btn_voice_cancel` | High | Yes | Corrected | David |
| f-044-2 | `webchat.ChatWidgetForm` | `txt_message` | High | Yes | Corrected | David |
| f-044-3 | `settings.WebchatTab` | `ibtn_copy` | Medium | Yes | Corrected | David |
| f-044-4 | `webchat.ChatWidgetForm` | `chat.contact.error` | High | Yes | Corrected | David |
| f-044-5 | `settings.WebchatTab` | `sw_enabled` | High | Yes | Corrected | David |
| f-044-6 | `webchat.ChatWidgetForm` | `txt_error` | High | Yes | Corrected | David |
| f-044-7 | `settings.WebchatTab` | `text_enabled_error` | High | Yes | Corrected | David |
| f-044-8 | `settings.WebchatTab` | `hdg_position` | High | Yes | Corrected | David |
| f-044-9 | `settings.WebchatTab` | `txt_days` | Low | Yes | Corrected | David |
| f-045-1 | `settings.VoiceTab` | `sw_voice` | High | Yes | Corrected | David |
| f-045-2 | `settings.VoiceTab` | `common.field.invalid.error` | High | Yes | Corrected | David |
| f-046-1 | `settings.WhatsAppTab` | `dlg_confirm` | High | Yes | Corrected | David |
| f-046-2 | `settings.WhatsAppTab` | `dlg_confirm` | High | Yes | Corrected | David |
| f-046-3 | `settings.WhatsAppTab` | `whatsapp.not_available.error`, `whatsapp.not_connected.error` | High | Yes | Corrected | David |
| f-047-1 | `settings.SmsTab` | `dlg_confirm` | High | Yes | Corrected | David |
| f-047-2 | `settings.SmsTab` | `dlg_vault` | High | Yes | Corrected | David |
| f-047-3 | `settings.SmsTab` | `dlg_confirm` | High | Yes | Corrected | David |
| f-047-4 | `settings.SmsTab` | `sms.not_connected.error` | High | Yes | Corrected | David |
| f-048-1 | `inbox.InboxForm` | `rp_threads` | Low | Yes | Corrected | David |
| f-048-2 | `inbox.ThreadForm` | `btn_send_edit` | Medium | Yes | Corrected | David |
| f-048-3 | `inbox.ThreadForm` | `txt_draft` | High | Yes | Corrected | David |
| f-048-4 | `inbox.ThreadForm` | `dlg_reason`, `dlg_faq` | High | Yes | Corrected | David |
| f-048-5 | `inbox.ThreadForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-048-6 | `inbox.ThreadForm` | `thread.too_long.error` | High | Yes | Corrected | David |
| f-048-7 | `inbox.ThreadForm` | `thread.faq.error` | High | Yes | Corrected | David |
| f-048-8 | `inbox.InboxForm` | `text_flags` | High | Yes | Corrected | David |
| f-048-9 | `inbox.InboxForm` | `btn_more` | Medium | Yes | Corrected | David |
| f-048-10 | `inbox.ThreadForm` | `li_reasons` | High | Yes | Corrected | David |
| f-048-11 | `inbox.ThreadForm` | `text_draft_state` | High | Yes | Corrected | David |
| f-049-1 | `queue.ActionQueueForm` | `ibm_snooze` | Medium | Yes | Corrected | David |
| f-049-2 | `queue.ActionQueueForm` | `txt_note` | High | Yes | Corrected | David |
| f-049-3 | `settings.ApprovalTab` | `rg_mode` | High | Yes | Corrected | David |
| f-049-4 | `queue.ActionQueueForm` | `dlg_note` | High | Yes | Corrected | David |
| f-049-5 | `queue.ActionQueueForm` | `btn_cancel` | High | Yes | Corrected | David |
| f-049-6 | `queue.ActionQueueForm` | `queue.until.error` | High | Yes | Corrected | David |
| f-049-7 | `queue.ActionQueueForm` | `text_priority` | High | Yes | Corrected | David |
| f-049-8 | `settings.ApprovalTab` | `txt_high`, `txt_delay`, `txt_attempts` | Low | Yes | Corrected | David |

## Elements added after the inspection of Step 26

Each was compared with sections 6 and 7 of the theme's `usage-guide.md`.

| Screen | Element | Component chosen | Closest ones compared |
|---|---|---|---|
| analytics.AnalyticsForm, settings.DataTab | `btn_year` | `Button` (outlined) | None better (`Link` goes to another place, and this loads the same screen; `IconButton` has no words; `Chip` is for a choice that stays shown) |
| crm.MergeForm | `btn_contacts` | `Button` (outlined) | None better (a `Link` is quieter than the one way on from an empty state; `IconButton` has no words) |
| bookings.PublicBookingForm | `btn_again` | `Button` (outlined) | None better (`IconButton` has no words; `Link` goes to another place) |
| dashboard.DashboardForm | `flow_cards` | `FlowPanel` (standard) | None in the theme: it has no container that wraps its items |
| onboarding.WizardForm | `hdg_step` | `Heading` | None better (`Text` is no heading for a screen reader) |
| onboarding.WizardForm | `text_step`, `text_pledge`, `text_statement` | `Text` | None better (`Card` has no text of its own) |
| onboarding.WizardForm | `btn_video` | `Button` (text) | None better (`Link` goes to another place; `IconButton` has no words) |
| onboarding.WizardForm | `btn_open_page` | `Button` (outlined) | None better (`Link` is quieter than the one way to do the step) |
| onboarding.WizardForm | `dd_language`, `dd_tone` | `DropdownMenu` (outlined) | None better (`ButtonGroup` is too wide for a phone with four or five choices; `RadioButton` takes more room) |
| onboarding.WizardForm | `txt_signature`, `txt_qualified`, `txt_urgent`, `txt_decline` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| onboarding.WizardForm | `rg_mode` | `RadioGroupPanel` with `RadioButton` | None better (`DropdownMenu` hides the three sentences to choose from) |
| onboarding.WizardForm | `cb_pledge` | `Checkbox` | None better (`Switch` takes effect at once; the pledge is given with the button) |
| onboarding.WizardForm | `sw_legal` | `Switch` | None better: f-026 specification names one switch |
| inbox.ThreadForm | `text_chat` | `Text` | None better (`Chip` is a button, and this has no action) |
| inbox.ThreadForm | `txt_chat` | `TextArea` (outlined) | None better (`TextBox` holds one line) |
| inbox.ThreadForm | `btn_chat` | `Button` (outlined) | None better (`Link` goes to another place; `IconButton` has no words) |

`layouts.ErrorLayout` no longer lists `col_content`, which the design review of Step 23 still compares.
