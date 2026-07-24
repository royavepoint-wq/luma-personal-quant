# Luma Copilot Instructions

## Required reading

Before modifying frontend code, read:

- `docs/design/luma-frontend-design.md`
- `apps/web/frontend.md`, when it exists
- `docs/i18n.md`, when it exists

Use the screenshots under `docs/design/reference/` as visual references.

The Markdown specifications take priority over generated Stitch code.

## Project architecture

This repository is a monorepo.

- Frontend: `apps/web`
- Backend: `apps/api`
- Infrastructure: `infrastructure`
- Documentation: `docs`

## Frontend stack

Use:

- Next.js App Router
- TypeScript
- Tailwind CSS
- next-intl
- lucide-react
- shadcn/ui only where it adds value

## Frontend coding rules

- Use strict TypeScript.
- Never use `any`.
- Prefer small reusable components.
- Separate API access from UI components.
- Do not hardcode user-facing text.
- Do not hardcode API records.
- Do not invent financial values.
- Do not replace API failures with mock data.
- Include loading, empty, success and error states.
- Use accessible labels and keyboard-friendly controls.
- Keep business types under `src/types`.
- Keep API functions under `src/lib`.
- Keep reusable layout components under `src/components/layout`.
- Keep translation files synchronized between English and Chinese.

## Design rules

Luma is a light, calm, premium personal investment workspace.

Avoid:

- Dark sidebar
- Trading terminal appearance
- Enterprise admin portal styling
- Execute Trade, Buy or Sell controls
- Fake portfolio metrics
- Fake charts
- Excessive visual density

## Change management

For every coding task:

1. Inspect the existing code before editing.
2. State the files that will be changed.
3. Implement only the requested scope.
4. Do not rewrite unrelated working code.
5. Run available type-check, lint and build commands.
6. Report changed files and remaining issues.