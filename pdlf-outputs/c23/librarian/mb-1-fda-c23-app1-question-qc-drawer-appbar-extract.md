---
title: "mb-1-fda-c23-app1-question-qc-drawer-appbar-extract"
doc-id: "mb-a8a1fe84"
updated: "2026-12-31"
type: record
aliases: ["mb-a8a1fe84"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- At which window widths does m3-custom-theme show the top app bar of m3.Layouts.NavigationDrawerLayout (slots app_bar_title, app_bar_links), and at which widths is it hidden? Every CSS rule that shows or hides .anvil-m3-top-app-bar or .anvil-m3-app-bar-links after .anvil-m3-navigation-drawer, with its media query, and the part of the form_template that holds those elements.

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`

Lines 276 to 287. Bar hidden by default (no media query); the next rule, for a bar after the drawer, sets no display

~~~~
.anvil-m3-top-app-bar  {
  display:none;
}

.anvil-m3-navigation-rail.anvil-m3-modal-navigation-drawer + .anvil-m3-top-app-bar, .anvil-m3-navigation-drawer + .anvil-m3-top-app-bar {
    z-index: 1;
    position: fixed;
    transition: background-color .25s;
    -webkit-transition: background-color .25s;
    -moz-transition: background-color .25s;
    -o-transition: background-color .25s;
  }
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`

Lines 289 to 311. Shows the bar: out-designer drawer at 980px and narrower, in-designer drawer at 780px and narrower

~~~~
@media(max-width: 980px) {
  .anvil-m3-navigation-drawer.anvil-m3-navigation-drawer-out-designer + .anvil-m3-top-app-bar {
    padding: 20px 16px 24px;
    justify-content: space-between;
    align-items: start;
    display: flex !important;
    width: 100%;
    column-gap: 24px;
    position: relative;
  }
}

@media(max-width: 780px) {
  .anvil-m3-navigation-drawer.anvil-m3-navigation-drawer-in-designer + .anvil-m3-top-app-bar {
    padding: 20px 16px 24px;
    justify-content: space-between;
    align-items: start;
    display: flex !important;
    width: 100%;
    column-gap: 24px;
    position: relative;
  }
}
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`

Lines 314 to 324. Shows the bar after any navigation drawer at 600px and narrower

~~~~
@media(max-width: 600px) {
  .anvil-m3-navigation-rail.anvil-m3-modal-navigation-drawer + .anvil-m3-top-app-bar, .anvil-m3-navigation-drawer + .anvil-m3-top-app-bar {
    padding: 20px 16px 24px;
    justify-content: space-between;
    align-items: start;
    display: flex !important;
    width: 100%;
    column-gap: 24px;
    position: relative;
  }
}
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`

Lines 334 to 352. Lays out the app bar links container: out-designer 980px, in-designer 780px. The 600px rule for links (354-362) names only the navigation rail

~~~~
@media(max-width: 980px) {
  .anvil-m3-navigation-drawer.anvil-m3-navigation-drawer-out-designer + .anvil-m3-top-app-bar .anvil-m3-app-bar-links {
    display: flex;
    padding-right: 16px;
    column-gap: 24px;
    align-items: center;
    justify-content: right;
  }
}

@media(max-width: 780px) {
  .anvil-m3-navigation-drawer.anvil-m3-navigation-drawer-in-designer + .anvil-m3-top-app-bar .anvil-m3-app-bar-links {
    display: flex;
    padding-right: 16px;
    column-gap: 24px;
    align-items: center;
    justify-content: right;
  }
}
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationDrawerLayout\form_template.yaml`

Lines 4 to 4. Template HTML: drawer, then the top app bar holding the title and links slots

~~~~
    html: "<div class=\"anvil-m3-structure\">\n\n  <div anvil-name=\"anvil-m3-navigation-drawer\" class=\"anvil-m3-navigation-drawer anvil-m3-navigation-drawer-out-designer\">\n  <!-- <div anvil-name=\"anvil-m3-drawer-close-btn\" class=\"anvil-m3-drawer-close-btn\"> -->\n    <!-- <span class=\"material-symbols-outlined\">menu_open</span>\n  </div> -->\n    <div class=\"anvil-m3-navigation-drawer-content\" anvil-slot=\"anvil-m3-navigation-drawer-content\">\n        <p anvil-if-slot-empty=\"anvil-m3-navigation-drawer-content\" class=\"anvil-designer-only\" style=\"font-style: italic;\">Add navigation links here</p>\n    </div>\n  </div>\n\n  <div anvil-name=\"anvil-m3-top-app-bar\" class=\"anvil-m3-top-app-bar\">\n    <!--TODO: change this to an icon button-->\n    <div class=\"anvil-m3-title-container\">\n      <div anvil-name=\"anvil-m3-drawer-open-btn\" class=\"anvil-m3-drawer-open-btn\">\n        <span class=\"material-symbols-outlined\">menu</span>\n      </div>\n      <div anvil-slot=\"anvil-m3-app-title\" class=\"anvil-m3-app-title\"><span anvil-if-slot-empty=\"anvil-m3-app-title\" class=\"anvil-designer-only\" style=\"font-style: italic;\">Drop optional title here</span></div>\n    </div>\n    <div class=\"anvil-m3-app-bar-links\" anvil-slot=\"anvil-m3-app-bar-links\"><span anvil-if-slot-empty=\"anvil-m3-app-bar-links\" class=\"anvil-designer-only\"  style=\"font-style: italic; font-size:14px;\">Drop optional icon buttons here</span></div>\n  </div>\n  \n  <div anvil-name=\"anvil-m3-navigation-drawer-scrim\" class=\"anvil-m3-navigation-drawer-scrim\"></div>\n  <div anvil-name=\"anvil-m3-sidesheet-scrim\" class=\"anvil-m3-sidesheet-scrim\"></div>\n  \n  <div class=\"anvil-m3-content anvil-m3-content-navigation-drawer\" anvil-slot=\"anvil-m3-content\" anvil-name=\"anvil-m3-content\">\n    <p anvil-if-slot-empty=\"anvil-m3-content\" class=\"anvil-designer-only\" style=\"font-style: italic;\">Add content here</p>\n  </div>\n  <div class=\"anvil-m3-sidesheet anvil-m3-open\" anvil-slot=\"anvil-m3-sidesheet\" anvil-name=\"anvil-m3-sidesheet\">\n    <p anvil-if-slot-empty=\"anvil-m3-sidesheet\" class=\"anvil-designer-only\" style=\"font-style: italic;\">Add optional sidesheet content here</p>\n  </div>\n  \n</div>\n\n"
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationDrawerLayout\form_template.yaml`

Lines 19 to 27. Which slot is which container

~~~~
slots:
  app_bar_links:
    index: 0
    set_layout_properties: {slot: anvil-m3-app-bar-links}
    target: {name: '', type: container}
  app_bar_title:
    index: 0
    set_layout_properties: {slot: anvil-m3-app-title}
    target: {name: '', type: container}
~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationDrawerLayout\__init__.py`

Lines 30 to 32. Which drawer class applies: out-designer in the running app, in-designer in the designer

~~~~
        if in_designer:
            self.nav_drawer.classList.remove('anvil-m3-navigation-drawer-out-designer')
            self.nav_drawer.classList.add('anvil-m3-navigation-drawer-in-designer')
~~~~

### 8. `C:\dev\project-library-global\adr-global\adr-responsive-behaviour-mechanism.md` > What Anvil's own documentation and forum say

Lines 24 to 24. The decision record on what the layout does on small screens; it gives no width and says nothing about wide screens

~~~~
- Separately and additionally confirmed: NavigationRailLayout and NavigationDrawerLayout auto-collapse to a modal drawer or app bar on small screens. This is genuinely native and automatic, and is a different mechanism from `wrap_on`.
~~~~

### 9. `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` > 2. Elements

Lines 48 to 51. Approved screens place always-available controls in the app_bar_links slot

~~~~
| `tooltip_switch` | `components.TooltipSwitch` in slot `app_bar_links` | The always-available tooltips control (UI Standards section 12) | — | — | — |
| `help_menu` | `components.HelpMenu` in slot `app_bar_links` | The always-available help video control | — | — | — |
| `ibtn_dashboard` | `IconButton` in slot `app_bar_links` | The always-available Dashboard control; an icon fits the app bar where a `Button` with words would not | — | — | `nav.dashboard.button.tooltip` |
| `avm_account` | `AvatarMenu` in slot `app_bar_links` | Shows who is signed in and holds the account actions in one place; `ButtonMenu` shows no person | — | — | `nav.account.menu.tooltip` |
~~~~

## Conflicts

- `C:\dev\project-library-global\shared-features\shared-f-010\screens.md` and `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`: screens.md lines 48-51 and theme.css lines 276-311: the screens call the controls in app_bar_links always available; the CSS displays the app bar after the drawer only at 980px and narrower (in the designer 780px and narrower)

## No source

- A written statement that the drawer layout app bar is meant to be hidden above 980px Looked in: catalogue: NavigationDrawerLayout top app bar width; catalogue: app_bar_links hidden wide windows; grep of theme.css and theme assets for top-app-bar and app-bar-links; grep of mb-1-fda-app1 theme and client_code for an override: none
