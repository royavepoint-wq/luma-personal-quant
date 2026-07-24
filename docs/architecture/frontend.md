# Luma Personal Quant Frontend Specification

## Product

Luma Personal Quant Workspace is a bilingual personal portfolio management and AI-assisted investment review application.

## Technology

* Next.js App Router
* TypeScript
* Tailwind CSS
* next-intl
* shadcn/ui
* lucide-react
* Native fetch API
* No global state-management library during the first MVP

## Supported locales

* English: `en`
* Simplified Chinese: `zh-CN`

Default locale:

* `en`

## Localized routes

All application pages must exist under:

`src/app/[locale]/`

Expected routes:

* `/en`
* `/en/portfolio`
* `/en/transactions`
* `/en/imports`
* `/en/journal`
* `/en/research`
* `/en/analytics`
* `/en/settings`

The same routes must work under `/zh-CN`.

## Backend

Frontend environment variable:

`NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1`

Existing endpoints:

* `GET /health`
* `GET /portfolios`
* `POST /portfolios`
* `GET /portfolios/{portfolio_id}`

The locale must not be appended to these API paths.

Correct:

`http://localhost:8000/api/v1/portfolios`

Incorrect:

`http://localhost:8000/api/v1/zh-CN/portfolios`

## Coding rules

* Use strict TypeScript.
* Do not use `any`.
* Do not hardcode user-facing English or Chinese text.
* Use `next-intl` for all user-facing messages.
* Separate API access from components.
* Keep API response types in `src/types`.
* Keep API functions in `src/lib/api`.
* Keep reusable components in `src/components`.
* Show loading, empty, success and error states.
* Never replace an API error with mock data.
* Never hardcode portfolio records.
* Use accessible labels for every form input.
* Do not expose database credentials in frontend code.
* Do not include investment calculations before real holdings data exists.
* Do not generate fake portfolio values.
* Do not implement automated trading.

## Target folder structure

src/
├── app/
│   ├── globals.css
│   └── [locale]/
│       ├── layout.tsx
│       ├── page.tsx
│       ├── portfolio/
│       │   └── page.tsx
│       ├── transactions/
│       │   └── page.tsx
│       ├── imports/
│       │   └── page.tsx
│       ├── journal/
│       │   └── page.tsx
│       ├── research/
│       │   └── page.tsx
│       ├── analytics/
│       │   └── page.tsx
│       └── settings/
│           └── page.tsx
├── components/
│   ├── layout/
│   │   ├── app-header.tsx
│   │   ├── app-sidebar.tsx
│   │   └── language-switcher.tsx
│   ├── dashboard/
│   │   ├── dashboard-content.tsx
│   │   ├── empty-workspace.tsx
│   │   └── metric-card.tsx
│   ├── portfolio/
│   │   ├── portfolio-card.tsx
│   │   ├── portfolio-form.tsx
│   │   └── portfolio-list.tsx
│   └── ui/
├── i18n/
│   ├── navigation.ts
│   ├── request.ts
│   └── routing.ts
├── lib/
│   ├── api.ts
│   ├── formatters.ts
│   └── utils.ts
├── types/
│   └── portfolio.ts
└── proxy.ts

messages/
├── en.json
└── zh-CN.json

## Application shell

The desktop application shell must contain:

* Fixed left sidebar
* Main content area
* Page header
* Portfolio selector
* Language switcher
* Responsive content container

Sidebar navigation:

* Dashboard
* Portfolio
* Transactions
* Imports
* Journal
* Research
* Analytics
* Settings

The current route must be highlighted.

## Language switcher

The language switcher must:

* Display English and 简体中文
* Preserve the current pathname
* Use locale-aware navigation APIs
* Avoid manually editing URL strings
* Remain visible on all main pages

## Dashboard MVP

Call:

`GET /portfolios`

Display:

* Number of portfolios
* Active positions as `0`
* Portfolio value as unavailable
* Total profit/loss as unavailable

Do not invent values before holdings APIs are implemented.

When no portfolio exists, display a localized empty state.

English:

* No portfolio data yet
* Create your first portfolio to start tracking investments.
* Create Portfolio

Chinese:

* 暂无投资组合数据
* 创建你的第一个投资组合，开始记录投资情况。
* 创建投资组合

## Create Portfolio form

Fields:

* `name`: required, 1–100 characters
* `base_currency`: CNY, HKD, USD or SGD
* `description`: optional, maximum 1000 characters

Submit to:

`POST /portfolios`

After success:

* Reset the form
* Refresh or update the portfolio list
* Display a localized success message

After failure:

* Preserve entered values
* Display a localized readable error
* Do not reload the browser page

## Portfolio type

Portfolio:

* `id`: string
* `name`: string
* `base_currency`: string
* `description`: string or null
* `created_at`: ISO datetime string
* `updated_at`: ISO datetime string

PortfolioCreate:

* `name`: string
* `base_currency`: string
* `description`: optional string

## Formatting

Use locale-aware formatting for:

* Currency
* Dates
* Numbers
* Percentages

Do not format values with manual string concatenation.

## Current implementation scope

Implement:

* Internationalization infrastructure
* English and Simplified Chinese messages
* Application shell
* Sidebar
* Language switcher
* Dashboard
* Portfolio list
* Create Portfolio form
* FastAPI integration
* Loading state
* Error state
* Empty state
* Placeholder pages

Do not implement yet:

* Screenshot OCR
* Holdings management
* Transaction import
* Market data integration
* AI research
* AI recommendations
* Automated trading
