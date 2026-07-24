<!-- BEGIN:nextjs-agent-rules -->
# This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` before writing any code. Heed deprecation notices.
<!-- END:nextjs-agent-rules -->

# Luma Frontend Agent Instructions

## Project

Luma is a desktop-first personal investment workspace.

Do NOT build a trading platform.

Focus on:

- Portfolio Management
- Investment Journal
- Research Workspace
- Dashboard

## Stack

- Next.js App Router
- TypeScript
- Tailwind
- next-intl
- shadcn/ui

## Rules

- Never hardcode strings.
- Always use next-intl.
- Never generate fake financial data.
- Components must be reusable.
- Keep business logic outside UI components.
- Prefer server components unless client state is required.

## Design

Follow docs/design/luma-frontend-design.md.