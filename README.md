# Habytat OS — KPI/KRI Performance Platform

A production-ready performance management platform built on AWS-native infrastructure. Track KPIs, monitor KRIs, manage leads, and administer CMS content — all in one place.

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14 (App Router) |
| Hosting | AWS Amplify Hosting |
| Backend | AWS Lambda (Python) + API Gateway |
| Database | AWS RDS PostgreSQL (t3.micro) |
| Auth | AWS Cognito (5 roles) |
| File Storage | AWS S3 |
| Email | AWS SES |
| DNS | Route 53 (user-configured) |

## Project Structure

```
habytat-os/
├── frontend/                 # Next.js 14 application
│   ├── app/
│   │   ├── login/          # Login/Register page
│   │   ├── dashboard/      # Main dashboard
│   │   ├── globals.css     # Tailwind CSS
│   │   ├── layout.tsx      # Root layout
│   │   └── page.tsx        # Root redirect
│   ├── lib/
│   │   ├── types.ts        # TypeScript interfaces
│   │   ├── auth.ts         # Cognito auth utilities
│   │   └── api.ts          # API client
│   ├── .env.local.example  # Env vars template
│   ├── next.config.ts       # Next.js config
│   └── package.json
└── backend/
    └── schema.sql           # PostgreSQL schema
```

## Features

### Roles & Permissions (5-tier hierarchy)
- 🛡️ **Super Admin** — Full system access
- 🏢 **Department Head** — Department management
- 📊 **Manager** — Team & KPI management
- 💼 **Executive** — Performance tracking
- 📈 **Analyst** — Data & metrics view

### Modules
- **KPI Management** — Create, assign, track KPIs with formulas
- **KRI Monitoring** — Risk thresholds with severity alerts
- **Task System** — Tasks with micro-tasks breakdown
- **Lead Management** — CMS lead pipeline
- **Content CMS** — Pages, posts, media
- **Role-based Dashboards** — Stats & actions per role

## Getting Started

### 1. Setup AWS Infrastructure

#### Cognito User Pool
```bash
aws cognito-idp create-user-pool --pool-name habytat-users
# Note: Pool ID and Client ID for .env.local
```

#### RDS PostgreSQL
```bash
aws rds create-db-instance \
  --db-instance-identifier habytat-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --allocated-storage 20 \
  --master-username habytat_admin
```

#### Run Schema
```bash
psql -h habytat-db.xxx.ap-south-1.rds.amazonaws.com \
  -U habytat_admin -d habytat_db -f backend/schema.sql
```

#### Lambda + API Gateway
Deploy backend Python handlers via AWS SAM or CDK. API Gateway → Lambda → RDS.

#### Amplify Hosting
```bash
# Connect via AWS Console
# Repository: GitHub repo with /frontend
# Build: npm run build && npm run start
# Environment: set .env.local vars in Amplify console
```

### 2. Environment Variables
Copy `.env.local.example` to `.env.local`:
```bash
cp .env.local.example .env.local
# Fill in your AWS values
```

### 3. Install & Build
```bash
cd frontend
npm install
npm run build
```

### 4. Run Locally
```bash
npm run dev
```

## Database Schema

The PostgreSQL schema includes:

| Table | Purpose |
|-------|---------|
| `departments` | Org units |
| `roles` | 5 role definitions |
| `users` | User accounts linked to Cognito |
| `kpis` | KPI definitions with formulas |
| `kpi_assignments` | KPI→User assignments |
| `kpi_performance` | Achievement tracking |
| `tasks` / `micro_tasks` | Task hierarchy |
| `kris` | Key Risk Indicators |
| `alerts` | Alert notifications |
| `leads` | CMS lead management |
| `content` | CMS pages/posts |

## API Endpoints

| Module | Endpoints |
|--------|----------|
| Auth | `POST /auth/login`, `/auth/register` |
| Users | `GET/POST/PUT/DELETE /users` |
| KPIs | `GET/POST/PUT /kpis`, `POST /kpis/assign` |
| Tasks | `GET/POST/PUT /tasks` |
| KRIs | `GET/POST/PUT /kris` |
| Alerts | `GET /alerts`, `POST /alerts/:id/acknowledge` |
| Leads | `GET/POST/PUT /leads` |
| Content | `GET/POST/PUT /content` |
| Dashboard | `GET /dashboard/summary`, `/dashboard/team` |

## AWS Architecture

```
Internet
    │
    ▼
AWS Amplify Hosting (Next.js)
    │
    ▼
API Gateway
    │
    ├──▶ Lambda (Python) ──► RDS PostgreSQL
    │
    ├──▶ Cognito (Auth)
    │
    ├──▶ S3 (File Storage)
    │
    └──▶ SES (Email)
```

## Notes

- Frontend is fully functional with mock data — API integration needed for production
- The backend Lambda layer is not included in this repo — needs separate deployment
- Cognito integration is wired up but requires actual AWS credentials to work
- All routes redirect to `/dashboard`; `/login` handles auth UI

## License

Private — Prabhu S N M
