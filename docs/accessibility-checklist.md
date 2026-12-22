# Portfolio accessibility checklist

Run through this list after changing layout, content, or interactions in `index.html`, and before pushing a visual update.

## Keyboard and focus

- [ ] Tab through the page from the top: every link, button, and form control is reachable in a logical order.
- [ ] The focused element is always visible against its background.
- [ ] Menus, dialogs, and the theme toggle can be opened, used, and dismissed with the keyboard alone.
- [ ] There are no keyboard traps, and `Esc` closes anything that opened over the page.

## Content and structure

- [ ] Headings follow a single outline (one `h1`, then `h2`/`h3` in order) with no skipped levels for styling.
- [ ] Every informative image has alt text that conveys its purpose; decorative images use empty alt text.
- [ ] Link text describes its destination without relying on surrounding text (avoid "click here").
- [ ] Form fields have visible labels, and error messages say what to fix.

## Visual checks

- [ ] Body text and interactive elements meet WCAG AA contrast in both light and dark themes.
- [ ] Information is never conveyed by colour alone (for example, project status also has a text label).
- [ ] The layout works at a 320px-wide viewport and at 200% browser zoom without horizontal scrolling or clipped content.
- [ ] Animations respect `prefers-reduced-motion` and nothing flashes more than three times per second.

## Final pass

- [ ] Run an automated check (browser accessibility audit or axe) and fix or note every new finding.
- [ ] Re-test the contact and resume links after any content edit.
