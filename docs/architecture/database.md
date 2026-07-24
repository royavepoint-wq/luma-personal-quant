
# Database Design

## Overview

The Luma Personal Investment Workspace uses PostgreSQL with SQLAlchemy 2.x and Alembic.

### Goals

- Support multiple portfolios
- Support multiple brokerage accounts
- Support multi-currency investments
- Store trades, cash transactions and holdings
- Support AI-assisted imports from screenshots and statements
- Maintain historical data for analytics and backtesting

| Component | Technology |
|---|---|
| Database | PostgreSQL |
| ORM | SQLAlchemy 2.x |
| Migration | Alembic |
| Primary Key | UUID |
| Monetary Values | NUMERIC(20,6) |
| Time | UTC Timestamp |

---

# Design Principles

- Portfolio-first architecture
- One portfolio contains many accounts
- Securities are normalized
- Historical records are immutable
- Financial values use Decimal (`NUMERIC`)
- UUID primary keys
- AI-ready import pipeline

---

# Entity Relationship

```text
Portfolio
    │
    └── Account
            ├── Trade
            │      └── Security
            │
            ├── CashTransaction
            │
            ├── HoldingSnapshot
            │      └── Security
            │
            └── ImportBatch
```

---

# Enumerations

## Currency

Shared PostgreSQL enum:

```text
currency_enum
```

Supported values

- CNY
- HKD
- USD
- SGD
- EUR
- GBP
- JPY

Used by

- portfolios.base_currency
- accounts.currency
- securities.currency
- trades.currency
- cash_transactions.currency

---

## CashTransactionType

Shared PostgreSQL enum:

```text
cash_transaction_type_enum
```

Supported values

- DEPOSIT
- WITHDRAWAL
- DIVIDEND
- INTEREST
- FEE
- TAX
- TRANSFER_IN
- TRANSFER_OUT
- OTHER

---

# Tables

## portfolios

Stores investment portfolios.

| Column | Type |
|---|---|
| id | UUID |
| name | String |
| description | Text |
| base_currency | currency_enum |
| created_at | Timestamp |
| updated_at | Timestamp |

Relationship

```text
Portfolio 1 ---- * Account
```

---

## accounts

Stores brokerage or investment accounts.

| Column | Type |
|---|---|
| id | UUID |
| portfolio_id | UUID |
| broker | String |
| account_number | String |
| currency | currency_enum |

Relationship

```text
Account 1 ---- * Trade
Account 1 ---- * CashTransaction
Account 1 ---- * HoldingSnapshot
Account 1 ---- * ImportBatch
```

---

## securities

Stores normalized security metadata.

| Column | Type |
|---|---|
| id | UUID |
| symbol | String |
| name | String |
| market | Enum |
| exchange | String |
| asset_type | Enum |
| currency | currency_enum |

Unique Constraint

```text
(symbol, exchange)
```

---

## trades

Stores executed trades.

| Column | Type |
|---|---|
| id | UUID |
| account_id | UUID |
| security_id | UUID |
| import_batch_id | UUID |
| trade_date | Date |
| side | Enum |
| quantity | NUMERIC(20,6) |
| price | NUMERIC(20,6) |
| currency | currency_enum |
| fee | NUMERIC(20,6) |

---

## cash_transactions

Stores all cash movements.

| Column | Type |
|---|---|
| id | UUID |
| account_id | UUID |
| transaction_date | Date |
| transaction_type | cash_transaction_type_enum |
| amount | NUMERIC(20,6) |
| currency | currency_enum |
| description | Text |

---

## holding_snapshots

Daily position snapshots.

| Column | Type |
|---|---|
| id | UUID |
| account_id | UUID |
| security_id | UUID |
| snapshot_date | Date |
| quantity | NUMERIC(20,6) |
| average_cost | NUMERIC(20,6) |
| market_price | NUMERIC(20,6) |
| market_value | NUMERIC(20,6) |
| unrealized_pnl | NUMERIC(20,6) |

---

## import_batches

Tracks AI/OCR imports.

| Column | Type |
|---|---|
| id | UUID |
| account_id | UUID |
| source | Enum |
| status | Enum |
| original_filename | String |
| created_at | Timestamp |

---

# Design Decisions

## Currency

A shared PostgreSQL enum (`currency_enum`) is used instead of VARCHAR(3).

Benefits:

- Prevent invalid currency codes
- Database validation
- Consistent API values
- IDE autocomplete
- Shared type across all tables

## Cash Transaction Type

Cash transaction types use a shared PostgreSQL enum to ensure consistency across all imports and APIs.

## Broker

Broker remains a String during the MVP because supported brokers may grow over time. A dedicated `brokers` table can be introduced later if needed.

## Future Extensions

- Multi-user support
- AI reconciliation
- Portfolio performance engine
- Strategy backtesting
- Dividend tracking
- Tax reporting
- Real-time market data
- Risk analytics
