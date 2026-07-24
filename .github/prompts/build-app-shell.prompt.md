---
description: Build the first Luma frontend application shell
---

Read these files before making any changes:

- `docs/design/luma-frontend-design.md`
- `.github/copilot-instructions.md`

Inspect the current `apps/web` project and package versions.

Implement only the frontend application shell:

- Light responsive sidebar
- Header
- Main content layout
- Dashboard page visual structure
- Dashboard empty state
- Placeholder routes for:
  - Portfolio
  - Transactions
  - Imports
  - Journal
  - Research
  - Analytics
  - Settings
- Active navigation styling
- Desktop-first responsive behaviour

Important constraints:

- Do not implement API integration yet.
- Do not install next-intl yet unless it is already installed.
- Do not implement language routing yet.
- Use English text temporarily only where needed to verify the shell.
- Centralize temporary navigation definitions so they can later use translations.
- Do not use fake portfolio values.
- Do not add charts.
- Do not add trading controls.
- Do not copy Stitch-generated code without adapting it to this repository.
- Preserve existing working backend code.

Before coding:

1. List the current relevant frontend files.
2. Explain the proposed component structure.
3. List dependencies that need to be installed.
4. Wait for approval before making large structural changes.

After implementation:

1. Run the frontend lint command.
2. Run the TypeScript/build check.
3. List all files changed.
4. Report any remaining errors.