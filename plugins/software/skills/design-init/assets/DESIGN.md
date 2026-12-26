# Product design guidelines

Identify the product, users, primary tasks, supported platforms and languages. Name the main design system and explain deviations.

## Tokens and usage

Link to theme files and symbols. Replace these web examples with product decisions. Keep values maintained in code in one place.

| Role | Example token | Example web values and usage |
| --- | --- | --- |
| Body | type.body | system-ui, 1rem/1.5, 400, normal tracking |
| Heading | type.heading | 1.5rem/1.3, 600, normal tracking, wrap long titles |
| Amount | type.amount | Body size, tabular figures and right alignment in tables |
| Background and foreground | surface, text | Light #FFFFFF and #202124, dark #17181A and #F5F5F5 |
| Primary action | action, onAction | #FFFFFF on #174BB8 with a distinct focus ring |
| Spacing | space | 4, 8, 12, 16, 24, 32px |
| Groups | field.gap, card.inset, section.gap | Label to value 8px, card padding 16px, sections 32px apart |
| Shape | radius.control, radius.card | Inputs 6px, cards 12px |
| Depth | shadow.overlay | Flat cards, popovers 0 4px 16px rgb(0 0 0 / 12%) |
| Size | control.minHeight, icon.size | Minimum height 44px, icons 20px, grow with text |
| Motion | motion.fast | 150ms, omit movement when reduced motion is enabled |

## Layout and states

- Example web layout. Below 640px use one column and 16px gutters. From 640px use two columns and 24px gutters. From 1024px use three columns and a maximum width of 1200px. Verify breakpoints against minimum content widths.
- Define wrapping and truncation for mixed Korean and English titles, long identifiers and large amounts. Limit horizontal table scrolling to the table.
- Document default, focused, disabled and error states for buttons, inputs, tables and dialogs. Specify which elements stay in place during loading and empty states. Provide cues beyond color.

## Verification

List representative screens and states, widths, themes, commands and approved baseline paths. Explain exceptions and their scope.
