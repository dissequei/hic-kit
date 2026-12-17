# Basic design system

A neutral starting point. Change the values in `tokens.css` to create your own identity.

Files: [tokens.css](tokens.css), [components.css](components.css), [components.md](components.md) (catalog) and [example.html](example.html).

## Rules
1. Components use only roles (`--surface`, `--ink`, `--primary`...), never literal colors.
2. Light and dark for every token; the theme follows the system until the person chooses (`<html data-theme>`).
3. Same identity on web and mobile; only the layout changes.
4. Minimum touch target of 44px.
5. `--primary` is for action and selection; status uses `--danger` and `--success`, always with text.

## Every screen
States: empty, loading, error, success and no permission.

## Accessibility
Semantic HTML, a label on every field, visible focus, keyboard navigation, WCAG AA contrast.

## Alignment checklist
- [ ] Edges aligned at top and bottom
- [ ] No unexplained empty area
- [ ] Checked on screen, desktop and mobile, with and without data
