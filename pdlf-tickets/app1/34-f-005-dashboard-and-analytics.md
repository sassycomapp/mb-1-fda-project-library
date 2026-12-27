---
title: "34: Dashboard and analytics"
status: open
labels: [ready-for-agent]
created: 2026-12-27
doc-id: "mb-3c1e3d01"
updated: "2026-12-27"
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

## Comments
