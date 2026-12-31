---
title: "mb-1-fda-c23-app1-question-qc-shell-extract"
doc-id: "mb-7ad177ed"
updated: "2026-12-31"
type: record
aliases: ["mb-7ad177ed"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC inspection, Step 23 task 1, app1: (1) is the top app bar of m3.Layouts.NavigationRailLayout (slots slot_2, slot_4) shown on wide windows; the CSS that shows or hides it

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`

Lines 270 to 287. The top app bar is hidden by default; rules without a media query

~~~~
.anvil-m3-top-app-bar.anvil-m3-scrolled {
  transition: background-color .25s; 
  background: linear-gradient(0deg, var(--anvil-m3-primary-overlay-2), var(--anvil-m3-primary-overlay-2)), var(--anvil-m3-background);
}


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

Lines 314 to 332. The only rule that shows the bar under the rail: 600px and narrower, modal drawer collapse; title container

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


.anvil-m3-title-container {
  display: flex;
  flex-wrap: wrap;
  column-gap: 16px;
  align-items: center;
}
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`

Lines 354 to 362. App bar links (slot_2 container) under the rail

~~~~
@media(max-width: 600px) {
  .anvil-m3-navigation-rail.anvil-m3-modal-navigation-drawer + .anvil-m3-top-app-bar .anvil-m3-app-bar-links {
    display: flex;
    padding-right: 16px;
    column-gap: 24px;
    align-items: center;
    justify-content: right;
  }
}
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationRailLayout\form_template.yaml`

Lines 8 to 28. slot_2 and slot_4 containers stand inside the top app bar, a sibling after the rail

~~~~
        <div anvil-name="anvil-m3-navigation-rail" class="anvil-m3-navigation-rail">
        <!-- <div anvil-name="anvil-m3-drawer-close-btn" class="anvil-m3-drawer-close-btn"> -->
          <!-- <span class="material-symbols-outlined">menu_open</span>
        </div> -->
        <!-- m3x: Expressive rail menu button (Step 7, E5); hidden unless rail_style is expressive -->
        <button anvil-name="m3x-rail-menu-btn" class="m3x-rail-menu-btn" type="button" aria-expanded="false" aria-label="Expand navigation"><span anvil-name="m3x-rail-menu-icon" class="material-symbols-outlined">menu</span></button>
        <div class="anvil-m3-navigation-rail-content" anvil-slot="anvil-m3-navigation-rail-content">
            <p anvil-if-slot-empty="anvil-m3-navigation-rail-content" class="anvil-designer-only" style="font-style: italic;">Add navigation links here</p>
        </div>
      </div>

      <div anvil-name="anvil-m3-top-app-bar" class="anvil-m3-top-app-bar">
        <!--TODO: change this to an icon button-->
        <div class="anvil-m3-title-container">
          <div anvil-name="anvil-m3-drawer-open-btn" class="anvil-m3-drawer-open-btn">
            <span class="material-symbols-outlined">menu</span>
          </div>
          <div anvil-slot="anvil-m3-app-title" class="anvil-m3-app-title"><span anvil-if-slot-empty="anvil-m3-app-title" class="anvil-designer-only" style="font-style: italic;">Drop optional title here</span></div>
        </div>
        <div class="anvil-m3-app-bar-links" anvil-slot="anvil-m3-app-bar-links"><span anvil-if-slot-empty="anvil-m3-app-bar-links" class="anvil-designer-only"  style="font-style: italic; font-size:14px;">Drop optional icon buttons here</span></div>
      </div>
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationRailLayout\form_template.yaml`

Lines 91 to 98. Which slot is which container

~~~~
  slot_2:
    index: 0
    set_layout_properties: {slot: anvil-m3-app-bar-links}
    target: {name: '', type: container}
  slot_4:
    index: 0
    set_layout_properties: {slot: anvil-m3-app-title}
    target: {name: '', type: container}
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\Layouts\NavigationRailLayout\__init__.py`

Lines 154 to 163. Which class navigation_rail_collapse_to puts on the rail, which the CSS selectors need

~~~~
    @property
    def navigation_rail_collapse_to(self, value) -> str:
        """The way the side navigation will collapse on mobile."""
        value = value.lower().replace('_', '-')
        for c in ['anvil-m3-bottom-app-bar', 'anvil-m3-modal-navigation-drawer']:
            self.nav_rail.classList.remove(c)
            self.content.classList.remove(c)
        self.nav_rail.classList.add(f"anvil-m3-{value}")
        self.content.classList.add(f"anvil-m3-{value}")

~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\NavigationRail.md` > 1. What it is

Lines 7 to 7. The only document statement on phone and wide behaviour of the rail; it does not name the app bar

~~~~
M3 Expressive replaces the 80 px navigation rail with a 96 px rail that has a menu button at the top. The menu button expands the rail to 220 px, where each destination shows its icon and full label side by side; it takes the place of a standard navigation drawer on larger windows. With the default value (`rail_style` standard) the layout keeps the base rail. Phone widths (under 600 px) keep the base behaviour in both styles: the rail becomes a bottom app bar or a modal drawer, as `navigation_rail_collapse_to` says.
~~~~

### 8. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\mb-1-fda-architecture-reference.md` > 9. Navigation

Lines 228 to 228. Which layout team members use on wide and narrow screens

~~~~
- Team members use the `m3` `NavigationRailLayout` on wide screens and `NavigationDrawerLayout` on narrow screens, with `NavigationLink` items: Action queue (home), Inbox, Contacts, Bookings, Follow-ups, Knowledge, Dashboard, Settings.
~~~~

### 9. `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` > Custom component register: app1

Lines 11 to 18. Components placed in the app bar of AdminLayout

~~~~
The custom components the application may hold (UI Standards section 3, items 5, 7 and 8). Each is an Anvil form under `client_code/components`, and its screen requirement is in the named feature.

| Component | Used by | Built from | Feature |
|---|---|---|---|
| `components.TooltipSwitch` | The app bar of `layouts.AdminLayout` | Theme components | f-006 |
| `components.HelpMenu` | Every layout's app bar | Theme components | f-006 |
| `components.VideoPlayer` | `components.HelpMenu` and the help page | Theme `Dialog` and `Button`, and one hidden widget around the browser's `video` element with a `track`, which the theme does not provide | f-006 |
| `components.AssistButton` | Every form that offers an AI assist | Theme components | f-022 |
~~~~

## Conflicts

- `C:\dev\dev-mb-1-fda\mb-1-fda-project-library\docs-local\design\app1\custom-component-register.md` and `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\theme.css`: The register places TooltipSwitch and HelpMenu in the app bar of AdminLayout; the theme CSS shows the rail layout top app bar only at 600px and narrower with the modal drawer collapse

## No source

- A document statement of where slot_2 and slot_4 appear on wide windows with the rail Looked in: grep slot_2 and slot_4: f-010, mb-1-fda docs-local, theme docs (only the slot lists in base-inventory.md and component-inventory.yaml); grep app bar and top bar: specifications-global, theme component docs
