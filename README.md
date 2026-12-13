# PeopleCore — Workforce & HR Management Platform

A role-based HRMS project built for the PeopleCore assessment. It includes employee self-service, manager approvals, HR administration, payroll summaries, attendance, leave, and workforce analytics using synthetic demo data.

## Stack
- Web: Next.js App Router, React, TypeScript, Tailwind CSS
- Business API: Node.js, Express, Prisma, JWT, bcrypt
- Data: PostgreSQL (source of truth), Redis (optional cache/queue integration)
- Analytics: Python FastAPI + Pydantic
- Deployment: Docker Compose locally; Render Blueprint for hosted services

## Local setup (Mac)
1. Install Docker Desktop and Node.js 20+.
2. In this folder run:
   ```bash
   cp .env.example .env
   docker compose up --build -d
   ```
3. Open `http://localhost:4317`.
4. Demo accounts and sample records are seeded automatically when the API container starts.

### Demo logins
All demo accounts use the password `Demo@12345`:
- HR Admin: `admin@peoplecore.demo`
- Manager: `manager@peoplecore.demo`
- Employee: `employee@peoplecore.demo`
- Payroll: `payroll@peoplecore.demo`

These are synthetic demo accounts. Change credentials and rotate `JWT_SECRET` before any public deployment. Never commit `.env`.

## Local URLs and ports
- Web: `http://localhost:4317`
- API health: `http://localhost:4318/health`
- API docs: `http://localhost:4318/api-docs`
- Analytics: `http://localhost:4319/health`
- PostgreSQL host port: `55439`
- Redis host port: `56389`

These are deliberately separate from previously used ports (3000/3001, 4000/4001, 5000, 5173, 8000/8001, 5432/55432, 6379/56379, and 18001).

## Render deployment
1. Push this folder to a new GitHub repository.
2. In Render choose **New → Blueprint**, connect the repository, and let `render.yaml` create the PostgreSQL database, Redis, API, analytics and web services.
3. After services are created, verify the service URLs and update `WEB_ORIGIN` on `peoplecore-api` and `API_INTERNAL_URL` on `peoplecore-web` if Render assigns different names/URLs.
4. Deploy. The API startup command applies the Prisma schema and seeds synthetic demo records automatically.

Render service plans and database availability/pricing are controlled by Render. The Blueprint is a deployment starting point; confirm generated service names, health checks, and environment variables in the dashboard before the first production deployment.

## Architecture and ownership
- Next.js renders the UI; it does not own business records.
- Express API owns authentication, authorization, employee, attendance, leave and payroll business rules.
- PostgreSQL is the authoritative data store. Prisma schema/migrations define its model.
- FastAPI owns workforce analytics calculations only; it does not duplicate authoritative HR records.
- Redis is an optional cache/queue dependency. Core CRUD works without cache availability.

## Security notes
- Passwords are hashed with bcrypt.
- JWTs are short-lived and role checks run on the API, not only in the UI.
- Salary fields are restricted to HR Admin and Payroll roles.
- Demo records are synthetic. Do not use real employee, salary, banking or identity data in this learning project.
- Before production: configure HTTPS, strong secrets, backups, retention, monitoring, rate limits, refresh-token rotation/revocation and formal security review.

## Current implementation scope
Implemented in this starter: sign-up/sign-in, role-aware dashboards, employee directory, attendance and leave requests, manager leave approvals, payroll summaries, synthetic analytics, API health checks and OpenAPI docs. External payroll/bank instructions, real email/calendar integrations, vector retrieval and autonomous write-capable agents are intentionally not connected. They must be implemented and tested before claiming the full 15-assessment brief is complete.
