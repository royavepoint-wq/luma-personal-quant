# Luma Frontend Design Specification

## Product identity

Product name:

Luma — Personal Investment Workspace

Luma is a calm personal workspace for organizing portfolios,
importing investment records, conducting research and reviewing
investment decisions.

It is not:

- A brokerage platform
- A trading terminal
- An automated trading system
- An enterprise administration portal
- A developer dashboard

## Current design reference

Visual reference files are stored under:

`docs/design/reference/`

Primary references:

- `dashboard-desktop.png`
- `dashboard-empty-desktop.png`
- `portfolio-desktop.png`
- `create-portfolio-modal.png`
- `journal-desktop.png`

Use these files as visual references, not as exact code specifications.

## Visual direction

The application should feel:

- Calm
- Premium
- Spacious
- Modern
- Personal
- Trustworthy
- Suitable for thoughtful, long-term investing

Use:

- Light theme
- Soft neutral page background
- White navigation and content surfaces
- Generous whitespace
- Rounded cards
- Subtle shadows
- Minimal borders
- Clear visual hierarchy
- Restrained accent colours
- Simple line icons

Avoid:

- Black or dark sidebar
- Trading-terminal appearance
- Neon colours
- Bright red and green trading interfaces
- Dense dashboard layouts
- Excessive cards
- Excessive charts
- Unnecessary gradients
- Fake investment metrics

## Suggested design tokens

These values are starting points, not rigid requirements.

### Background

- Application background: `#F8FAFC`
- Primary surface: `#FFFFFF`
- Secondary surface: `#F9FAFB`

### Text

- Primary text: `#0F172A`
- Secondary text: `#475569`
- Muted text: `#94A3B8`

### Border

- Default border: `#E2E8F0`

### Accent

Use a restrained blue, indigo or blue-grey accent.

### Shape

- Standard control radius: 10–12px
- Card radius: 16px
- Avoid square, harsh card edges

### Shadow

Use very subtle shadows only where they improve hierarchy.

## Application shell

### Desktop

- Light left sidebar
- Sidebar width approximately 240–260px
- Top header
- Main content container
- Generous page margins
- Maximum content width where appropriate

### Tablet

- Collapsible sidebar
- Two-column content where practical

### Mobile

- Sidebar becomes a navigation drawer
- Single-column page layout
- Compact header
- Language selector remains accessible

## Sidebar

Navigation:

- Dashboard
- Portfolio
- Transactions
- Imports
- Journal
- Research
- Analytics
- Settings

Requirements:

- Light background
- Subtle divider
- Clearly highlighted active route
- Calm hover states
- Consistent icons
- Settings positioned near the bottom where practical

## Header

The header may contain:

- Current page context
- Portfolio selector
- Base currency
- Language switcher
- Profile/avatar area

Do not include:

- Execute Trade
- Buy
- Sell
- Place Order
- Automated trading controls

## Dashboard

The dashboard is the home of the investment workspace, not a trading screen.

Primary content:

- Personal welcome heading
- Short workspace description
- Quick actions
- Portfolio section
- Empty onboarding state
- Recent workspace activity when data exists

Quick actions:

- Create Portfolio
- Import Holdings
- Start Research
- Review Journal

When no portfolio exists, display:

- A small, calm illustration
- One short title
- One short description
- Create Portfolio action
- Optional Import Holdings action

Do not display fake:

- Portfolio value
- Profit/loss
- Market movement
- Allocation
- Performance charts
- Risk warnings

## Portfolio page

Current supported content:

- Page heading
- Page description
- Create Portfolio action
- Portfolio list
- Portfolio cards
- Portfolio empty state
- Create Portfolio modal or form

Portfolio card fields:

- Portfolio name
- Description
- Base currency
- Created date

Do not show holdings or performance data before those APIs exist.

## Create Portfolio form

Fields:

- Portfolio Name
- Base Currency
- Description

Supported currencies:

- CNY
- HKD
- USD
- SGD

Actions:

- Create Portfolio
- Cancel

The form must support:

- Validation
- Loading state
- API error state
- Success state
- Retaining entered values after an API failure

## Internationalization

Supported locales:

- English: `en`
- Simplified Chinese: `zh-CN`

The design reference shows the English interface.

Do not display English and Chinese together except inside the
language selector.

Examples of incorrect rendering:

- `Dashboard / 仪表盘`
- `Portfolio / 投资组合`

All user-facing content must come from translation resources.

The English and Chinese versions use the same component layout.

## Data integrity rules

Never invent financial data to make the interface look complete.

Use:

- Empty states
- Unavailable indicators
- Disabled future modules
- Explanatory messages

Do not silently use mock data when an API request fails.

## Current backend contract

Base URL:

`http://localhost:8000/api/v1`

Endpoints:

- `GET /health`
- `GET /portfolios`
- `POST /portfolios`
- `GET /portfolios/{portfolio_id}`

Portfolio fields:

- `id`
- `name`
- `base_currency`
- `description`
- `created_at`
- `updated_at`

The frontend locale must not be added to the FastAPI URL.

## First implementation scope

Implement only:

- Application shell
- Responsive sidebar
- Header
- Language switcher placeholder
- Dashboard visual structure
- Portfolio route placeholder
- Other navigation route placeholders

Do not implement API integration during the first shell task.
Do not implement screenshots or OCR.
Do not add fake financial information.