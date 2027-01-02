---
title: "mb-1-fda-c26-app1-rules-ui-standards-extract"
doc-id: "mb-122ef09d"
updated: "2027-01-02"
type: record
aliases: ["mb-122ef09d"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 26 app1: UI Standards that a screens.md must meet for DC-16 (theme, components, text, layout, controls, buttons, tooltips, help, dashboard, roles, accessibility, contents)

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 2. Theme

Lines 17 to 27. One theme; properties only from its documentation

~~~~
## 2. Theme

1. Every Mybizz application uses `m3-custom-theme` as its only theme dependency.
2. The theme's package name is `m3`. In code and in form templates, `m3.` always means `m3-custom-theme`.
3. The theme's documentation, in the `m3-custom-theme-project-library` repository, is the single source for every component's type, properties, events and writeback property:
   - `docs/base-inventory.md` for the components the theme inherits;
   - `docs/components/<Component>.md` for each component the theme adds;
   - `docs/component-inventory.yaml`, the same facts for tools, generated from the theme's component definitions by `tools/build_inventory.py` and never edited by hand. Each application keeps a copy in `tests/` for `ts_scan.py`.
4. A component property that is not in that documentation does not exist. No agent guesses a component, a property or a value.

Why: one theme and one source of component facts stop two component sets, or two descriptions of one component, from entering an application.
~~~~

### 2. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 3. Components

Lines 29 to 39. Full theme usage; cited by DC-16

~~~~
## 3. Components

1. **Design from the full theme.** Each element of a screen uses the `m3-custom-theme` component that serves it best, chosen from the whole component set (for example Chip, Tabs, Dialog, Snackbar, FloatingActionButton, ListItem, TopAppBar, NavigationBar, ButtonGroup, Badge, LoadingIndicator). A plainer component is never used where a better-fitting theme component exists.
2. **Theme first.** A form uses an Anvil standard component only where the theme has no component for that purpose.
3. **Allowed standard components.** The Anvil standard components a form may use are exactly those listed in `approved_components` in the application's `ts-config.yaml`.
4. **Banned components:** `Label` (use the theme's `Text`), `HtmlTemplate`, `HtmlPanel`, and every Anvil Extras component.
5. **Custom components** exist only where the application's custom component register names them. A custom component is built from theme components.
6. **Repeated data** is shown with a `RepeatingPanel` and an item template form, never with HTML loops or strings built in code.
7. **Custom components and widgets.** A reusable element is a custom component: an Anvil form written in Python, with its own properties and events. A widget, which wraps third-party JavaScript, HTML or CSS, is used only for a third-party library, a browser feature or custom drawing, and sits hidden behind a custom component's interface.
8. **Reuse threshold.** A custom component is shared only when it is used in two or more places. An element used in one place stays inside its form.
9. **RichText** is used only for text whose formatting comes from the user or from content, never for layout.
~~~~

### 3. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 4. Form Files

Lines 49 to 50. Module path as the identity of a form

~~~~
5. A form's identity is its module path: the folders below `client_code`, then the form name, joined by dots (for example `auth.LoginForm`). The module path is unique, even where two forms share a name.
6. Every reference to a form uses its module path: the access matrix, the screen requirement, the spec sheet, routes and `anvil.yaml`.
~~~~

### 4. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 5. Naming

Lines 86 to 90. Names

~~~~
## 5. Naming

1. Component names follow the prefixes in [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md).
2. No form, component, file or folder name contains a hyphen. Anvil names are Python names.
3. An event handler is named `<component_name>_<event>`, for example `btn_save_click`. This is the name Anvil itself generates.
~~~~

### 5. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 6. Text

Lines 92 to 96. Phrase keys

~~~~
## 6. Text

1. Every visible text in a form template is a phrase key, never words, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) sets out.
2. Every form's `__init__` calls `translate_form(self)` once the form's components exist.
3. Every phrase key a form uses exists in `en.py` with its English text.
~~~~

### 6. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 7. Colour, Roles and Layout

Lines 98 to 129. Colour, layouts, widths

~~~~
## 7. Colour, Roles and Layout

1. Every colour comes from the theme's colour roles. A form template holds no hex, `rgb()`, `rgba()` or `hsl()` value.
2. Light and dark mode come from the theme's palettes. A form holds no colour scheme of its own.
3. Three status colours are fixed for every Mybizz application, the same in every palette, and used by role name only:

   | Role | Meaning | Value |
   |---|---|---|
   | `status-success` | Success, completed | `#2DB52D` |
   | `status-pending` | Pending, unresolved | `#FF6600` |
   | `status-error` | Failure | the theme's `error` role |

4. A component's role is set in the form template as `prop:role="<role>"`, using a role the theme defines. Code sets a role only where the role changes while the form is open.
5. Every page form sits on a layout form from the application's `layouts` package. Every layout form is built on a theme layout: `NavigationDrawerLayout` or `NavigationRailLayout`.
6. Responsive behaviour is set per container with `wrap_on`, as [[[default:adr-global/adr-responsive-behaviour-mechanism]]](C:/dev/project-library-global/adr-global/adr-responsive-behaviour-mechanism.md) sets out. No form uses pixel breakpoints.
7. `ColumnPanel` is the default container and `FlowPanel` holds horizontal rows; `XYPanel` is not used for layout. A card's content sits in the card's own content container.
8. Each type of screen has one width and one pattern:

   | Screen type | Maximum width | Pattern |
   |---|---|---|
   | Sign-in and sign-up | 400px | Centred card |
   | List | 1200px | Full width: header, filters, data grid |
   | Dashboard | 1200px | Full width: metric cards |
   | Editor, viewer, form | 900px | Full width: sectioned panels |
   | Public page | 900px | Full width: content sections |
   | Settings | 1000px | Full width: tabs and panels |
   | Onboarding | 600px | Centred card with a step indicator |
   | Card in a grid | 320px | Embedded |
   | Modal form | 480px | Dialog |
   | Modal detail | 640px | Dialog |

   The theme's layout roles give these widths: `width-` followed by `sign-in`, `list`, `dashboard`, `editor`, `public`, `settings`, `onboarding`, `grid-card`, `modal-form` or `modal-detail`, set on the screen's outermost `ColumnPanel`. That panel is named `col_page`, and a screen requirement names it only by its stated width. A tab inside a settings page has none, because the settings page carries the width.
~~~~

### 7. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 8. Controls and Text Styles

Lines 131 to 155. Buttons, dialogs, messages, errors, waiting

~~~~
## 8. Controls and Text Styles

1. A screen has at most one filled button, for its primary action. Secondary actions use outlined buttons; low-emphasis actions use text buttons.
2. Text styles follow the theme's type roles: page title `headline-large`; section title `headline-small`; card or panel title `title-medium`; body text `body-medium`; caption `body-small`. Field labels are the input components' own labels.
3. Text inputs, dropdowns and date pickers use the outlined appearance.
4. Dropdown items are set in code.
5. A password field hides its text.
6. A failed input shows the component's own error state, with the message in its supporting text.
7. A guided multi-step task uses the layout's sidesheet: the data of each step is carried in `self.item`, and the server is called once, at the last step. Signing in is not such a task: its steps stay on their centred card, and each step calls the server.
8. **Dialogs.** A `Dialog` has a headline, which is a phrase key, and its content sits in a `ColumnPanel` with the role of its width. Its action button is filled and named for what it does, never only "Confirm". An action that cannot be undone, or that stops something working, asks first in a dialog. One dialog shows at a time: a dialog that asks first takes the place of the one that is open, and choosing to do nothing brings that one back. Where the action itself is a cancellation, the other button says what is kept ("Keep booking"), never "Cancel". Its Cancel button is outlined. A filled button inside a dialog is the one filled button while the dialog is open.
9. **Messages.** The result of an action shows in a `Snackbar`, unless the screen requirement names another place.
10. **A refused or failed call never passes in silence.** A screen requirement lists the errors that are its own, each with its place and its text. These errors are the same on every form, so a screen requirement does not list them:

   | Error | What happens | Phrase key | English text |
   |---|---|---|---|
   | `not_allowed`, for a signed-in user | `Snackbar` | `common.action.refused.error` | You cannot do this. Reload the page and try again. |
   | `not_allowed`, when the session has ended | The sign-in page opens, and after sign-in the same form opens again | `auth.signin.idle.message` | You were signed out after 30 minutes without activity. Sign in again. |
   | `fresh_second_factor_needed` | The sign-in page opens, and after sign-in the form it came from opens and carries out the waiting action once | `auth.signin.fresh.message` | For your safety, sign in again to do this. |
   | `demo_read_only` | `Snackbar` | `common.demo_read_only.error` | The demo cannot be changed. Make changes in your own account. |
   | `rate_limited` | `Snackbar` | `common.rate_limited.error` | Too many tries. Wait a little, then try again. |
   | `not_found` | `Snackbar` | `common.not_found.error` | This is no longer here. Reload the page. |
   | No connection, `unavailable`, or any other failure | `Snackbar`; what the user typed stays | `common.failed.error` | That did not work. Try again. |

11. **Waiting.** While a form waits for its first data, and while an action runs, a `LoadingIndicator` named `load_wait` shows, with `label` `common.loading.label` "Please wait", and the button that started the action is disabled. A screen requirement does not list it.
12. **Typed work is not lost in silence.** When a user leaves a form, or a tab of it, with something typed or chosen and not saved, a `Dialog` named `dlg_leave` asks first: headline `common.leave.title` "Leave without saving?", text `common.leave.body` "What you changed here is not saved.", filled button `common.leave.button` "Leave", outlined button `common.leave.stay.button` "Keep editing". The Cancel button of a dialog, search fields and filters do not ask. A palette that is only previewed does not ask: the saved one returns. A screen requirement does not list it.
~~~~

### 8. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 9. Navigation

Lines 157 to 163. Navigation and routes

~~~~
## 9. Navigation

1. The sidebar of a layout uses the layout's own `NavigationLink` components.
2. A click handler made in a loop captures its loop values as default arguments, for example `lambda f=form_class, **event_args: self._nav_click(f)`, because a lambda without them takes the loop's last value.
3. A form opened with parameters is opened through its imported class, for example `open_form(BookingViewerForm(booking_id=row['booking_id']))`.
4. A public, shareable page is a route of Anvil's Routing dependency (`@router.route(...)`). A routed form's constructor is `def __init__(self, routing_context, **properties)`, and the form reads its parameters from `routing_context.params`.
5. `navigate_to` is never used.
~~~~

### 9. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 10. Data and Behaviour

Lines 165 to 171. Server functions, writeback, empty state

~~~~
## 10. Data and Behaviour

1. A form is presentation only. Each event handler calls a server function or a client module function; logic lives in modules, as [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sets out.
2. Every server function a form calls exists before the form is built.
3. An input that edits data is bound with a writeback binding (`writeback:<property>="..."`) on the property its theme documentation marks as writeback.
4. Every form that shows data has an empty state of exactly four components: an icon, a heading, a body text and a primary action button. Where a search or a filter leaves a list empty that holds rows, the heading is `common.no_match.heading` "Nothing matches" and the body text `common.no_match.body` "Change the search or the filter."; a screen requirement does not list these two texts.
5. A form template holds no sample data.
~~~~

### 10. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 11. Access

Lines 173 to 176. Roles and the access matrix

~~~~
## 11. Access

1. Every form is listed in the application's `access-matrix.yaml`, under `forms`, keyed by its module path, with a scope for every role.
2. A form a role may not use is hidden from that role's navigation and refused when opened directly.
~~~~

### 11. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 12. Always-Available Controls

Lines 178 to 189. Tooltips, help menu, dashboard link and Return

~~~~
## 12. Always-Available Controls

1. Three controls are always available. **Help videos** shows on every page. **Tooltips on/off** shows for every signed-in user, on the admin layout and, where customers sign in, on the customer layout; a visitor has no saved preference. **Dashboard** shows for team members only, on the admin layout; a customer or visitor has no dashboard:
   - **Tooltips on/off:** switches tooltips on or off for the signed-in user. The choice is saved in the user's preferences and applies on every page.
   - **Help videos:** opens a menu listing a help video link for every process on the current page. The menu has a switch to show all help videos or only those of the current page. Each video plays in the user's language, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) sets out.
   - **Dashboard:** opens the dashboard.
2. The controls live in the layout forms: the admin layout holds all three; the customer, blank and error layouts hold Help videos; the customer layout also holds Tooltips on/off where customers sign in. A server-served page, which sits on no layout, holds a link to its help video.
3. Every actionable component has a tooltip. The tooltip is a phrase key, and it shows only while the user has tooltips switched on.
4. The dashboard shows each user only what that user's role may see, as the application's access matrix sets out.
5. The dashboard has a clear **Return** button that takes the user back to the page the dashboard was opened from.

Why: help, tooltips and the dashboard must always be one click away, so that no user is ever stuck on a page without guidance or a way back.
~~~~

### 12. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 13. Accessibility

Lines 191 to 203. Accessibility

~~~~
## 13. Accessibility

1. Every form meets WCAG 2.2 AA.
2. Every flow can be completed by keyboard, in a logical order, and keyboard focus is always visible.
3. A dialog or sidesheet holds keyboard focus until it closes, and Escape closes it.
4. Every icon-only button has a name: its `label`. A `Switch` has a `label` too.
5. Every error message says what to fix.
6. No state is shown by colour alone: error, success and required states also carry an icon and a text.
7. Every text and control colour pair reaches 4.5:1 contrast for normal text and 3:1 for large text and controls, in light and dark mode.
8. Every touch target is at least 44 by 44 pixels, with at least 8 pixels between neighbouring targets.
9. Motion follows the user's reduced-motion setting.
10. Every picture has its `alt_text`: what it holds, or empty where the text beside it says the same.
11. A `Text` that appears with a result or an error has `live` True, so a screen reader speaks it.
~~~~

### 13. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 14.1 Screen Requirement

Lines 209 to 223. Nine sections and the status field; cited by DC-16

~~~~
### 14.1 Screen Requirement

- **Location:** one section, headed by the form's name, in the `screens.md` of the feature that owns the form, modelled on `docstd-screens-model` in `project-library-global`.
- **Read by:** Claude Code.
- **Front matter:** the `screens.md` says `status: draft` until David approves every form in it, then `status: approved`. Only an approved screen requirement is built.
- **Contents:**
  1. the form's module path, purpose, layout and route;
  2. every element of the screen, with the theme component chosen for it and the reason;
  3. the data each element shows, by table and column in the application schema (`docs-local\application-schema.md`);
  4. every user action, with the server function it calls and the result it gives;
  5. the empty state;
  6. the scope of every role, for the access matrix;
  7. the phrase key of every visible text and every tooltip, with its English text;
  8. every process on the page, with the help video that explains it;
  9. the user flows the form takes part in.
~~~~
