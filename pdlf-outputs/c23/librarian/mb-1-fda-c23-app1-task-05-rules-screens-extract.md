---
title: "mb-1-fda-c23-app1-task-05-rules-screens-extract"
doc-id: "mb-1fc7c957"
updated: "2027-01-01"
type: record
aliases: ["mb-1fc7c957"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- Step 23, task 05: the UI, language and customisation rules that every screen of f-016 and f-026 is held against

## Passages

### 1. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > Mybizz — UI Standards

Lines 17 to 40. Theme and choice of components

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

### 2. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > Mybizz — UI Standards

Lines 86 to 186. Naming, text, layout, widths, controls, navigation, data, access, always-available controls, accessibility

~~~~
## 5. Naming

1. Component names follow the prefixes in [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md).
2. No form, component, file or folder name contains a hyphen. Anvil names are Python names.
3. An event handler is named `<component_name>_<event>`, for example `btn_save_click`. This is the name Anvil itself generates.

## 6. Text

1. Every visible text in a form template is a phrase key, never words, as [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) sets out.
2. Every form's `__init__` calls `translate_form(self)` once the form's components exist.
3. Every phrase key a form uses exists in `en.py` with its English text.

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

   The theme's layout roles give these widths: `width-` followed by `sign-in`, `list`, `dashboard`, `editor`, `public`, `settings`, `onboarding`, `grid-card`, `modal-form` or `modal-detail`, set on the screen's outermost `ColumnPanel`.

## 8. Controls and Text Styles

1. A screen has at most one filled button, for its primary action. Secondary actions use outlined buttons; low-emphasis actions use text buttons.
2. Text styles follow the theme's type roles: page title `headline-large`; section title `headline-small`; card or panel title `title-medium`; body text `body-medium`; caption `body-small`. Field labels are the input components' own labels.
3. Text inputs, dropdowns and date pickers use the outlined appearance.
4. Dropdown items are set in code.
5. A password field hides its text.
6. A failed input shows the component's own error state, with the message in its supporting text.
7. A guided multi-step task uses the layout's sidesheet: the data of each step is carried in `self.item`, and the server is called once, at the last step.

## 9. Navigation

1. The sidebar of a layout uses the layout's own `NavigationLink` components.
2. A click handler made in a loop captures its loop values as default arguments, for example `lambda f=form_class, **event_args: self._nav_click(f)`, because a lambda without them takes the loop's last value.
3. A form opened with parameters is opened through its imported class, for example `open_form(BookingViewerForm(booking_id=row['booking_id']))`.
4. A public, shareable page is a route of Anvil's Routing dependency (`@router.route(...)`). A routed form's constructor is `def __init__(self, routing_context, **properties)`, and the form reads its parameters from `routing_context.params`.
5. `navigate_to` is never used.

## 10. Data and Behaviour

1. A form is presentation only. Each event handler calls a server function or a client module function; logic lives in modules, as [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sets out.
2. Every server function a form calls exists before the form is built.
3. An input that edits data is bound with a writeback binding (`writeback:<property>="..."`) on the property its theme documentation marks as writeback.
4. Every form that shows data has an empty state of exactly four components: an icon, a heading, a body text and a primary action button.
5. A form template holds no sample data.

## 11. Access

1. Every form is listed in the application's `access-matrix.yaml`, under `forms`, keyed by its module path, with a scope for every role.
2. A form a role may not use is hidden from that role's navigation and refused when opened directly.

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

## 13. Accessibility

1. Every form meets WCAG 2.2 AA.
2. Every flow can be completed by keyboard, in a logical order, and keyboard focus is always visible.
3. A dialog or sidesheet holds keyboard focus until it closes, and Escape closes it.
4. Every icon-only button has a name.
5. Every error message says what to fix.
6. No state is shown by colour alone: error, success and required states also carry an icon and a text.
7. Every text and control colour pair reaches 4.5:1 contrast for normal text and 3:1 for large text and controls, in light and dark mode.
8. Every touch target is at least 44 by 44 pixels, with at least 8 pixels between neighbouring targets.
9. Motion follows the user's reduced-motion setting.

~~~~

### 3. `C:\dev\project-library-global\specifications-global\spec-ui-standards.md` > 14.1 Screen Requirement

Lines 191 to 205. The nine parts of a screen requirement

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

### 4. `C:\dev\project-library-global\specifications-global\spec-translation.md` > Translation

Lines 15 to 45. Languages, what is translated, phrase keys

~~~~
## 1. Languages

| Code | Language | Variant | Gateway locale |
|---|---|---|---|
| `en` | English | United Kingdom | `en-GB` / `en_GB` |
| `fr` | French | France | `fr` / `fr_FR` |
| `es` | Spanish | Spain | `es` / `es_ES` |
| `de` | German | Germany | `de` / `de_DE` |
| `it` | Italian | Italy | `it` / `it_IT` |

- The business language (`business_profile.app_language`) sets the public website, documents, sample data and emails to people without an account; each user's screens, emails and help videos follow that user's own language (`users.language`). The chat window's own texts follow the visitor's browser language where it is offered (f-044 rule 3). Which language each text uses is in [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) and its specification section 1.1 (decision 26).
- English is the source language. A language is offered only when every phrase key exists in it.
- No right-to-left language is offered.
- Gateway locale: Stripe takes the first form.

## 2. What is translated

| Translated | Not translated |
|---|---|
| Every fixed screen text: headings, labels, buttons, menus, placeholders, tooltips, empty states, messages, errors, alerts | The client's own content: services, products, blog posts, pages, email templates the client writes |
| The public website's fixed text | Names and data entered by people |
| System emails, invoice and quote PDFs, customer statements | |
| Sample data | |
| Help videos (one version per language) | |

## 3. Phrase keys

- Every fixed text has a phrase key: lowercase words joined by dots, from general to particular, for example `booking.confirm.button`, `invoice.status.overdue`.
- A key names its place and purpose, never its English wording, so the English can change without breaking any other language.
- One key per meaning. The same English word with two meanings has two keys.

~~~~

### 5. `C:\dev\project-library-global\specifications-global\spec-translation.md` > 5. Screens

Lines 70 to 75. Room for longer languages

~~~~
## 5. Screens

- The Designer holds the phrase key as each component's visible text (text, placeholder, tooltip, title, items). It never holds words.
- Each form's `__init__` calls `translate_form(self)` after `self.init_components(**properties)`. `translate_form` walks every component of the form and replaces each phrase key with its text. Text set later in code uses `t()`.
- Server functions never return finished text for display. They return a phrase key and its values (`{"message": "booking.slot_taken", "values": {...}}`), and the browser calls `t()`.
- Layouts allow for text up to 40% longer than English: buttons and labels wrap or grow, never cut text off. Layouts are checked in German, the longest of the five.
~~~~

### 6. `C:\dev\project-library-global\specifications-global\spec-nomenclature.md` > 1.6 Anvil application code

Lines 112 to 183. Component name prefixes

~~~~
**Components:** every component's Python name starts with its type's prefix, followed by its purpose in lowercase with underscores, for example `btn_save` or `txt_email`.

Theme components (`m3-custom-theme`):

| Component | Prefix |
|---|---|
| Avatar | `av_` |
| AvatarMenu | `avm_` |
| Badge | `bdg_` |
| BottomSheet | `bsh_` |
| Button | `btn_` |
| ButtonGroup | `bgrp_` |
| ButtonMenu | `bmenu_` |
| Card | `card_` |
| CardContentContainer | `cc_` |
| Carousel | `car_` |
| Checkbox | `cb_` |
| Chip | `chip_` |
| CircularProgressIndicator | `cpi_` |
| DatePicker | `dp_` |
| Dialog | `dlg_` |
| Divider | `div_` |
| DropdownMenu | `dd_` |
| FabMenu | `fabm_` |
| FileLoader | `fu_` |
| FloatingActionButton | `fab_` |
| Heading | `hdg_` |
| IconButton | `ibtn_` |
| IconButtonMenu | `ibm_` |
| InteractiveCard | `icard_` |
| LinearProgressIndicator | `lpi_` |
| Link | `lnk_` |
| ListItem | `li_` |
| LoadingIndicator | `load_` |
| MenuItem | `mnu_` |
| NavigationBar | `navbar_` |
| NavigationLink | `nav_` |
| PaneLayout | `pane_` |
| RadioButton | `rb_` |
| RadioGroupPanel | `rg_` |
| SearchBar | `srch_` |
| SidesheetContent | `side_` |
| Slider | `sld_` |
| SplitButton | `split_` |
| Switch | `sw_` |
| Tabs | `tabs_` |
| Text | `text_` |
| TextArea | `txt_` |
| TextBox | `txt_` |
| TimePicker | `tp_` |
| ToggleIconButton | `tib_` |
| Toolbar | `tbar_` |
| TopAppBar | `appbar_` |

A decorative IconButton, with no click event, takes `ico_` instead of `ibtn_`, for example `ico_empty_vault`.

Anvil standard components, used only where `approved_components` in `ts-config.yaml` lists them:

| Component | Prefix |
|---|---|
| ColumnPanel | `col_` |
| FlowPanel | `flow_` |
| LinearPanel | `lin_` |
| GridPanel | `grid_` |
| DataGrid | `dg_` |
| DataRowPanel | `drp_` |
| RepeatingPanel | `rp_` |
| Image | `img_` |
| Spacer | `sp_` |
| Timer | `tmr_` |
| Plot | `plot_` |
| RichText | `rt_` |
~~~~

### 7. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\DESIGN.md` > Mybizz-FDA — DESIGN

Lines 25 to 48. The design choices, tone and status colours of the application

~~~~
## Choices

| Choice | Mybizz-FDA |
|---|---|
| Design system | Material Design 3 through `m3-custom-theme` |
| Typography | Roboto throughout |
| Starting palette | `professional_blue`, until the business chooses another of the theme's eight |
| Starting mode | `system`: light or dark as the device is set |
| User choice | The Owner or a Manager chooses the palette for the whole business; no user chooses a mode |
| Menu style | `standard` |
| Logo and imagery | The business's own logo, uploaded to its business profile (f-004). The application holds no imagery file of its own |
| Tone of text | As below |

Palette and mode follow [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) rules 3, 4 and 5.

## Tone of text

Clear, calm and practical. Short, plain sentences say what happened and what to do next. Friendly, never chatty. No technical jargon, no exaggeration, no pushing.

This is the tone of the English phrase texts, on the screens shared by every Mybizz product and on the screens of Mybizz-FDA.

## Status colours

The success and pending colours are an added signal only. The status word is always written beside them, and the word and every control take the theme's text and control colour roles.
~~~~
