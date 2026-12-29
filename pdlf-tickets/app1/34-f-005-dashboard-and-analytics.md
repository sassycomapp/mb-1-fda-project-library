---
title: "34: Dashboard and analytics"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-3c1e3d01"
updated: "2026-12-28"
type: ticket
tags: ["reports", "screens"]
aliases: ["mb-3c1e3d01"]
---

## Description

Cards, activity feed, alerts, analytics views, PDF and CSV export and scheduled reports from the summary tables. Confirm PDF rendering on the App Server here.

- **Feature:** f-005; folder `shared-features\shared-f-005\`
- **Forms:** dashboard.DashboardForm, analytics.AnalyticsForm. Where `access-matrix.yaml` `forms` names a form differently, its key takes this name
- **Server functions:** get_dashboard, get_activity_feed, get_alerts, act_on_alert, dismiss_alert, get_analytics, export_view, schedule_report, cancel_report, list_reports
- **Tables:** daily_summary, dashboard_alerts, report_schedules, service_performance, practitioner_performance
- **Depends on:** 18, 26, 28

### Acceptance tests

f-005-AT-01, f-005-AT-02, f-005-AT-03, f-005-AT-04, f-005-AT-05, f-005-AT-08, f-005-AT-09, f-005-AT-10, f-005-AT-11, f-005-AT-12, f-005-AT-13, f-005-AT-14, f-005-AT-15, f-005-AT-16, f-005-AT-17, f-005-AT-18, f-005-AT-19, f-005-AT-20, f-005-AT-21, f-026-AT-25, f-049-AT-19

Plus the catalogue tests of the test plan that apply to the paths touched: ST-01 to ST-15, LG-01 to LG-07, SC-01 to SC-07, SC-09, SC-12, SC-13 and BR-01 to BR-07.

### Security criteria

- B2 every server function states its access rule; tables are `client: none`; identity comes from the session; row ownership checked.

### From the plan

Common. Data: internal figures, life of instance. Staff own, no Customers. Exports audited.

## Links

- **Governs:** [[[mb-1-fda-project-library:docs-local/design/app1/threat-model]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/threat-model.md) (B2); [[[mb-1-fda-project-library:docs-local/mb-1-fda-architecture-reference]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/mb-1-fda-architecture-reference.md) (the build standard); [[[mb-1-fda-project-library:docs-local/design]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md) (the design system).
- **Uses:** [[[mb-1-fda-project-library:pdlf-tickets/app1/26-f-049-approval-and-action-queue]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/26-f-049-approval-and-action-queue.md) (must be finished first); [[[mb-1-fda-project-library:pdlf-tickets/app1/28-f-021-1-follow-up]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/pdlf-tickets/app1/28-f-021-1-follow-up.md) (must be finished first); [[[default:anvil-docs/other-concepts/creating-pdf-files/_index]]](C:/dev/project-library-global/anvil-docs/other-concepts/creating-pdf-files/_index.md) (PDF export); [[[mb-1-fda-project-library:docs-local/application-schema]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/application-schema.md) (the tables).
- **Built from:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the feature this ticket builds); [[[default:shared-features/shared-f-005/specification]]](C:/dev/project-library-global/shared-features/shared-f-005/specification.md) (how it works); [[[default:shared-features/shared-f-005/screens]]](C:/dev/project-library-global/shared-features/shared-f-005/screens.md); [[[default:shared-features/shared-f-005/shared-f-005-schema]]](C:/dev/project-library-global/shared-features/shared-f-005/shared-f-005-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-005/tests]]](C:/dev/project-library-global/shared-features/shared-f-005/tests.md); [[[default:shared-features/shared-f-026/tests]]](C:/dev/project-library-global/shared-features/shared-f-026/tests.md); [[[default:shared-features/shared-f-049/tests]]](C:/dev/project-library-global/shared-features/shared-f-049/tests.md); [[[mb-1-fda-project-library:docs-local/design/app1/test-plan]]](C:/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/design/app1/test-plan.md).
- **Topics:** reports; screens.

## Comments
