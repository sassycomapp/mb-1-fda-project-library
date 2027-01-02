---
title: "mb-1-fda-c23-app1-question-qc-keyboard-theme-extract"
doc-id: "mb-1fcdcaed"
updated: "2027-01-02"
type: record
aliases: ["mb-1fcdcaed"]
---
# Extract

Copied from the sources by `extract.py`. The text between the marks is the source, word for word.

## Request

- QC, Step 23, app1: can m3-custom-theme InteractiveCard and a clickable ListItem be reached with Tab and activated by keyboard (component documentation and source; tabindex, key handlers)

## Passages

### 1. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\_Components\InteractiveCard.py`

Lines 22 to 51. InteractiveCard source: what it inherits and the only listener it adds

~~~~
class InteractiveCard(Card):
    _anvil_properties_ = [enabled_property, *Card._anvil_properties_]
    _anvil_events_ = [click_event, *Card._anvil_events_]

    def __init__(self, **properties):
        super().__init__(**properties)
        self.init_components(**properties)
        # Module component props don't get their default values initialized by default. This makes sure the enabled setter has run.
        self.enabled = self.enabled
        self.dom_nodes['anvil-m3-card'].classList.toggle('anvil-m3-interactive', True)
        self.dom_nodes['anvil-m3-card'].addEventListener("click", self._handle_click)

    @anvil_prop(default_value=True)  # m3x: see enabled_property (Step 7, E7).
    @property
    def enabled(self, value) -> bool:
        """If True, this component allows user interaction."""
        self.dom_nodes['anvil-m3-card'].classList.toggle('anvil-m3-disabled', not value)

    def _handle_click(self, event):
        event.preventDefault()
        self.raise_event(
            "click",
            event=event,
            keys={
                "shift": event.shiftKey,
                "alt": event.altKey,
                "ctrl": event.ctrlKey,
                "meta": event.metaKey,
            },
        )
~~~~

### 2. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\_Components\Card\__init__.py`

Lines 17 to 35. The base class of InteractiveCard: its set-up

~~~~
class Card(CardTemplate):
    def __init__(self, **properties):
        self.tooltip_node = None
        self.tag = ComponentTag()
        self._props = properties
        self._tooltip_node = None
        self.init_components(**properties)

    def _anvil_get_unset_property_values_(self):
        el = self.dom_nodes["anvil-m3-card"]
        rv = get_unset_spacing(el, el, self.spacing)
        return {"spacing": rv}

    def add_component(self, component, slot="card-content-slot", **layout_props):
        super().add_component(component, slot=slot, **layout_props)

    def _set_class_of_nodes(self, appearance, val):
        self.dom_nodes['anvil-m3-card'].classList.toggle(f'anvil-m3-{appearance}', val)
        self.dom_nodes['content'].classList.toggle(f'anvil-m3-{appearance}', val)
~~~~

### 3. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\_Components\Card\form_template.yaml`

Lines 4 to 13. The HTML element of the card, as written (InteractiveCard has no template of its own)

~~~~
  properties:
    html: |-
      <!-- <div anvil-name="anvil-m3-card-component" style="display: flex"> -->
        <div anvil-name="anvil-m3-card" class="anvil-m3-card anvil-m3-card-direction-column">
          <div anvil-slot="card-content-slot" anvil-name="content" class="anvil-m3-card-content">
            <p anvil-name="empty-content" anvil-if-slot-empty="card-content-slot" style="color: #BBB"><i>Card Content</i></p>
          </div>
        </div>
      <!-- </div> -->
  type: HtmlTemplate
~~~~

### 4. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\anvil-m3\card.css`

Lines 48 to 53. Style of an interactive card

~~~~
.anvil-m3-card.anvil-m3-interactive {
  cursor: pointer;
}
.anvil-m3-card.anvil-m3-interactive.anvil-m3-disabled {
  cursor: not-allowed;
}
~~~~

### 5. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\base-inventory.md` > `m3._Components.InteractiveCard`

Lines 599 to 618. The component documentation of InteractiveCard: events and properties

~~~~
## `m3._Components.InteractiveCard`

Specification: this file.

Events: `click`, `show`, `hide`.

| Property | Type | Options | Default | Writeback | Description |
|---|---|---|---|---|---|
| `enabled` | boolean |  | True |  | If True, this component allows user interaction. |
| `palette` | string |  |  |  | m3x: The palette of this card only, one of m3x_theming.PALETTES. Empty: the palette of the page. |
| `visible` | boolean |  | True |  | If True, the component will be displayed. |
| `role` | themeRole |  |  |  | A style for this component defined in CSS and added to Roles. |
| `tag` | object |  |  |  | Use this property to store any extra data for the component. |
| `align` | enum | left, center, right, full | left |  | The position of this component in the available space. |
| `appearance` | enum | elevated, filled, outlined | elevated |  | A predefined style for this component. |
| `spacing` | spacing |  |  |  | The margin and padding (pixels) of the component. |
| `background_color` | color |  |  |  | The colour of the background of this component. |
| `tooltip` | string |  |  |  | The text to display when the mouse is hovered over this component. |
| `border` | string |  |  |  | The border of this component. Can take any valid CSS border value. |
| `orientation` | enum | column, row | column |  | The orientation of the content in this Card |
~~~~

### 6. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\Card.md` > Card and InteractiveCard (check against the M3 specification)

Lines 1 to 21. Theme record of the check of Card and InteractiveCard

~~~~
# Card and InteractiveCard (check against the M3 specification)

Base components `m3.Card` and `m3.InteractiveCard`. CSS fix `theme/assets/m3x/card-fixes.css`.

## 1. Result of the check

The base cards were compared with the current M3 card tokens (Jetpack Compose `ElevatedCardTokens`, `FilledCardTokens` and `OutlinedCardTokens`). M3 Expressive adds no new card variants.

| Part | Specification | Base | Result |
|---|---|---|---|
| Shape | Corner medium (12 px) | 12 px | Matches |
| Elevated | Surface Container Low, level 1; hover level 2; pressed level 1 | Same | Matches |
| Filled | Surface Container Highest, level 0; hover level 1; pressed level 0 | Same | Matches |
| Outlined | Surface, 1 px Outline Variant, level 0; hover level 1; pressed level 0 | Same | Matches |
| Hover and pressed state layers | On Surface at 8 % and 10 % | The base overlays, which follow the palette and the light or dark mode | Matches |
| Disabled | Elevated: Surface, level 1, 38 %. Filled: Surface Variant, 38 %. Outlined: Outline at 12 %, 38 % | Elevated and filled match; outlined kept Outline Variant | Fixed: a disabled outlined card's border uses Outline |
| Enabled by default | Every component is enabled unless told otherwise | `InteractiveCard.enabled` had no default, so a card created in code without `enabled=True` was disabled | Fixed: `enabled` defaults to True |

## 2. API

Unchanged.
~~~~

### 7. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\upstream-edits.md` > Edits to base (upstream v1.2.6) files

Lines 29 to 29. Theme change record for InteractiveCard

~~~~
| `client_code/_Components/InteractiveCard.py` | Gave the `enabled` property a default of `True`, in `enabled_property` and in its `@anvil_prop`. Marked `# m3x:`. | Base fault: without a default, a card created in code without `enabled=True` was disabled (E7). |
~~~~

### 8. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\lessons.md` > Lessons learned

Lines 27 to 27. Theme lesson record for InteractiveCard

~~~~
| 23 | The "enabled" demo card behaved as disabled | The base `InteractiveCard.enabled` property had no default value, so a card created in code without `enabled=True` read `enabled` as None, which counts as disabled. The older demo used only plain Cards, so nothing showed it. | Every boolean property has an explicit default. Demo every base component in the state a developer gets without setting anything, created in code as well as in the designer. |
~~~~

### 9. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\ListItem.md` > 2. Anatomy (M3 specification)

Lines 24 to 24. ListItem clickable states and focus ring

~~~~
| Clickable states | Hover, focus and pressed layers in the headline colour. Focus ring: 3 px Secondary, inside the item |
~~~~

### 10. `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\components\ListItem.md` > 3. How it works

Lines 33 to 34. ListItem documentation on Tab, Enter and Space

~~~~
- A ListItem is a container: a control added to it (in code with `add_component`, or by dropping it on the item in the designer) goes into the trailing slot at the end of the item. A click on that control belongs to the control, not to the item.
- With `clickable` set to `True`, the item reacts to the mouse, can be reached with the Tab key and clicked with Enter or Space, and raises `click`. A disabled item raises no events.
~~~~

### 11. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\_Components\ListItem\__init__.py`

Lines 13 to 38. ListItem listeners and key handler

~~~~
    def __init__(self, **properties):
        self.tag = ComponentTag()
        self._props = properties
        self.init_components(**properties)
        node = self.dom_nodes["m3x-list-item"]
        node.addEventListener("click", self._on_click)
        node.addEventListener("keydown", self._on_keydown)

    def add_component(self, component, slot=_SLOT, **layout_props):
        """Add a control, such as a Switch or Checkbox, at the end of the item."""
        super().add_component(component, slot=slot, **layout_props)

    # ---- interaction ---------------------------------------------------------

    def _from_slot(self, event):
        # A click on a control in the trailing slot belongs to that control.
        return bool(event.target.closest(".m3x-list-item-trailing-slot"))

    def _on_click(self, event):
        if self.clickable and self.enabled and not self._from_slot(event):
            self.raise_event("click")

    def _on_keydown(self, event):
        if event.key in ("Enter", " ") and not self._from_slot(event):
            event.preventDefault()
            self._on_click(event)
~~~~

### 12. `C:\dev\dev-m3-custom-theme\m3-custom-theme\client_code\_Components\ListItem\__init__.py`

Lines 62 to 79. ListItem role and tabindex

~~~~
    def _update_state(self):
        node = self.dom_nodes["m3x-list-item"]
        interactive = bool(self.clickable)
        self._toggle("m3x-list-item-clickable", interactive)
        self._toggle("m3x-list-item-selected", self.selected)
        self._toggle("m3x-list-item-disabled", interactive and not self.enabled)
        if interactive:
            node.setAttribute("role", "button")
            node.setAttribute("tabindex", "0" if self.enabled else "-1")
            node.setAttribute("aria-disabled", "false" if self.enabled else "true")
        else:
            node.setAttribute("role", "listitem")
            node.removeAttribute("tabindex")
            node.removeAttribute("aria-disabled")
        if self.selected:
            node.setAttribute("aria-current", "true")
        else:
            node.removeAttribute("aria-current")
~~~~

### 13. `C:\dev\dev-m3-custom-theme\m3-custom-theme\theme\assets\m3x\list-item.css`

Lines 178 to 194. ListItem visible keyboard focus

~~~~
.m3x-list-item-clickable:focus-visible::before {
  opacity: var(--m3x-state-focus-opacity);
}

.m3x-list-item-clickable:active::before {
  opacity: var(--m3x-state-pressed-opacity);
}

.m3x-list-item-clickable:has(.m3x-list-item-trailing-slot:hover)::before,
.m3x-list-item-clickable:has(.m3x-list-item-trailing-slot:active)::before {
  opacity: 0;
}

.m3x-list-item-clickable:focus-visible {
  outline: var(--m3x-focus-indicator-thickness) solid var(--m3x-focus-indicator-color);
  outline-offset: calc(-1 * var(--m3x-focus-indicator-thickness));
}
~~~~

## No source

- A statement in the theme documentation, either way, on keyboard focus or keyboard activation of InteractiveCard, and any tabindex, key handler or focus style for it in the theme source Looked in: grep tabindex, keydown, focus over theme/assets and client_code; `docs/components/Card.md`, base-inventory.md, usage-guide.md, upstream-edits.md, lessons.md
- A line about InteractiveCard or ListItem in mb-1-fda-theme-faults.md Looked in: grep of the file for InteractiveCard, ListItem, keyboard, tabindex; the whole file read
