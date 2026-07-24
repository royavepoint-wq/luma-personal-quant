# Luma - Personal Investment Workspace

> An AI-assisted personal investment workspace for long-term investors.

![Status](https://img.shields.io/badge/status-MVP%20Development-blue)
![Frontend](https://img.shields.io/badge/Frontend-Next.js-black)
![Backend](https://img.shields.io/badge/Backend-FastAPI-green)
![Database](https://img.shields.io/badge/Database-PostgreSQL-blue)

---

# Overview

Luma is a desktop-first AI-powered investment workspace designed for individual investors.

Unlike traditional trading platforms, Luma focuses on helping investors:

- Organize investment portfolios
- Track transactions
- Import holdings from screenshots
- Conduct AI-assisted investment research
- Record investment journals
- Review investment performance
- Build long-term investing habits

Luma is **NOT** a trading platform.

Instead, it acts as a personal investment operating system where AI assists decision-making while keeping the investor in control.

---

# Vision

Build an AI-native investment workspace that helps investors:

- Think before investing
- Keep investment records
- Learn continuously
- Make evidence-based decisions
- Review performance objectively

Future versions may support:

- Multiple brokers
- Automatic portfolio synchronization
- AI research agents
- Quantitative strategy workspace
- Multi-device synchronization

---

# MVP Scope

## Phase 1

✅ Portfolio Management

- Portfolio List
- Portfolio Creation
- Portfolio Summary

---

## Phase 2

Transaction Management

- Buy
- Sell
- Dividend
- Cash Deposit
- Cash Withdrawal

---

## Phase 3

Dashboard

- Portfolio Overview
- Allocation
- Daily Change
- Performance

---

## Phase 4

Investment Journal

- Investment Thesis
- Decision History
- Review Notes

---

## Phase 5

Research Workspace

- Watchlist
- Company Notes
- AI Research Assistant

---

## Phase 6

Import Center

- Screenshot Upload
- OCR
- AI Review
- Import Confirmation

---

## Phase 7

Analytics

- Performance
- Asset Allocation
- Sector Exposure
- Risk Analysis

---

# Architecture

```
                        ┌────────────────────────┐
                        │      Web Browser       │
                        └────────────┬───────────┘
                                     │
                          Next.js (Frontend)
                                     │
                                     │ REST API
                                     │
                        ┌────────────▼────────────┐
                        │       FastAPI API       │
                        └────────────┬────────────┘
                                     │
                 ┌───────────────────┼────────────────────┐
                 │                   │                    │
          Portfolio Service   Transaction Service   Research Service
                 │                   │                    │
                 └───────────────────┼────────────────────┘
                                     │
                              SQLAlchemy ORM
                                     │
                              PostgreSQL Database
```

---

# Tech Stack

## Frontend

- Next.js (App Router)
- TypeScript
- Tailwind CSS
- shadcn/ui
- next-intl
- React Hook Form
- Zod

---

## Backend

- FastAPI
- SQLAlchemy
- Alembic
- Pydantic
- uv
- PostgreSQL

---

## Infrastructure

- Docker Compose
- GitHub
- GitHub Copilot
- VS Code

---

# Project Structure

```
luma-personal-quant/

apps/
├── api/
│   ├── app/
│   ├── alembic/
│   └── tests/
│
├── web/
│   ├── src/
│   ├── messages/
│   └── public/
│
docs/
├── architecture/
├── design/
├── api/
└── decisions/
│
.github/

infrastructure/

README.md
ROADMAP.md
TODO.md
CHANGELOG.md
```

---

# Development Workflow

```
Requirement

↓

Design

↓

Markdown Specification

↓

Frontend UI

↓

Backend API

↓

Integration

↓

Testing

↓

Commit

↓

GitHub
```

Every feature should follow this workflow.

---

# Local Development

## Prerequisites

Install:

- Node.js 22+
- Python 3.12+
- uv
- Docker Desktop
- PostgreSQL (Docker)
- Git

---

# Clone Project

```bash
git clone <repository-url>

cd luma-personal-quant
```

---

# Start Database

```bash
docker compose up -d
```

Verify:

```bash
docker ps
```

---

# Start Backend

```bash
cd apps/api

uv run uvicorn app.main:app --reload
```

Backend:

```
http://localhost:8000
```

Swagger:

```
http://localhost:8000/docs
```

ReDoc:

```
http://localhost:8000/redoc
```

---

# Start Frontend

```bash
cd apps/web

npm install

npm run dev
```

Frontend:

```
http://localhost:3000
```

---

# Running the Project

Open three terminals.

### Terminal 1

Database

```bash
docker compose up -d
```

### Terminal 2

Backend

```bash
cd apps/api

uv run uvicorn app.main:app --reload
```

### Terminal 3

Frontend

```bash
cd apps/web

npm run dev
```

---

# Internationalization

Supported languages:

- English
- Simplified Chinese

Localization is implemented using:

```
next-intl
```

Folder structure:

```
messages/

en.json

zh-CN.json
```

---

# API

Current modules:

- Portfolio
- Transaction
- Research
- Dashboard

Documentation:

```
/docs
```

Generated automatically by FastAPI.

---

# Database

Main entities

- Portfolio
- Transaction
- Holding
- Security
- Journal
- Research Note

Database migrations:

```
Alembic
```

---

# Coding Standards

## Frontend

- TypeScript only
- Functional Components
- App Router
- Tailwind CSS
- Reusable UI Components
- No inline styles

---

## Backend

- FastAPI
- SQLAlchemy ORM
- Service Layer Pattern
- Pydantic Validation
- RESTful API Design

---

# Git Workflow

Feature branches

```
feature/portfolio

feature/dashboard

feature/import

feature/research
```

Commit example

```
feat: implement portfolio management module

fix: portfolio validation

refactor: simplify portfolio service
```

---

# Roadmap

See

```
ROADMAP.md
```

---

# Current Status

Completed

- Project initialization
- Frontend shell
- Localization foundation
- Database foundation
- SQLAlchemy models
- Alembic migrations

In Progress

- Portfolio Management

Planned

- Dashboard
- Transaction Management
- Screenshot Import
- OCR
- AI Research
- Analytics

---

# Long-term Vision

Luma aims to become an AI-native investment workspace rather than a traditional investment application.

Future capabilities include:

- AI Portfolio Review
- AI Investment Coach
- AI Research Agent
- Multi-Broker Integration
- Quantitative Strategy Workspace
- Mobile Companion App
- Cloud Synchronization
- Enterprise Wealth Workspace

---

# License

Private Project

Copyright © 2026 Roy Yuan

All Rights Reserved.