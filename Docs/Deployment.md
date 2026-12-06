# Deployment & Infrastructure Specification — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 5.2, 5.3, 6.5, 11, 12)

---

## 1. Approved Infrastructure Stack (SRS Sections 6.5 & 12.1)

| Component | Approved Technology / Service | Role |
|---|---|---|
| **Hosting** | Hostinger VPS | Production container hosting |
| **Containerization** | Docker | Packaging & isolating application services |
| **Reverse Proxy** | Nginx | TLS termination, static/SPA serving, API proxying |
| **DNS & CDN** | Cloudflare | DNS management, CDN caching, edge DDoS/TLS protection |
| **Version Control & CI/CD** | GitHub | Source control and automated deployment pipeline |
| **Error Monitoring** | Sentry | Real-time frontend/backend/worker error tracking |
| **Managed Data & Auth** | Supabase | Hosted PostgreSQL, Supabase Auth, RLS, Realtime |
| **Managed Object Storage** | Backblaze B2 | Off-server media object storage |

---

## 2. Production Containerized Components (SRS Section 12.1)

1. **Frontend Application** (React.js static/built bundle served via Nginx/CDN)
2. **Django Backend** (Django + DRF running under Gunicorn)
3. **Celery Worker Services** (processing `sms_queue`, `rcs_queue`, `email_queue`, `calling_queue`, `media_queue`, `reports_queue`, `notifications_queue`)
4. **Celery Beat Scheduler** (recurring and scheduled jobs)
5. **Redis Service** (broker & cache)
6. **Nginx Reverse Proxy** (routing HTTPS traffic to frontend and Gunicorn backend)
7. **External Managed Services:** Supabase PostgreSQL, Supabase Auth, Backblaze B2, and selected communication providers.

```mermaid
flowchart LR
    User["User Browser"] -->|"HTTPS"| CF["Cloudflare (DNS & CDN)"]
    CF -->|"HTTPS"| Nginx["Nginx Reverse Proxy (Hostinger VPS)"]
    subgraph VPS["Hostinger VPS (Docker)"]
        Nginx --> FE["React.js Frontend"]
        Nginx --> Gunicorn["Django + DRF (Gunicorn)"]
        Gunicorn <--> Redis["Redis"]
        Redis <--> Workers["Celery Workers"]
        Beat["Celery Beat"] --> Redis
    end
    Gunicorn & Workers --> Supa["Supabase (PostgreSQL + Auth)"]
    Gunicorn & Workers --> B2["Backblaze B2"]
    Gunicorn & Workers --> Ext["External SMS/RCS/Voice/Email Providers"]
    FE & Gunicorn & Workers --> Sentry["Sentry Error Monitoring"]
```

---

## 3. Environment & Deployment Requirements (SRS Section 12.2)

- **Environments:** Separate **development** and **production** environments (and staging if approved).
- **Configuration:** Environment-based configuration via environment variables; maintain `.env.example` without real secrets; never commit `.env` or private keys to GitHub.
- **HTTPS & Domain:** Full HTTPS enforcement across Cloudflare, Nginx, and backend/frontend origins (`ALLOWED_HOSTS`, CORS, secure cookies).
- **Database Migration Management:** Controlled, automated/verified Django and Supabase migration execution during deployments.
- **Automated Deployment Pipeline:** CI/CD workflow via GitHub (linting, automated tests, container build, zero/low-downtime deploy — exact pipeline design `PENDING OWNER APPROVAL`).
- **Health Checks & Monitoring:** Server health checks, service availability monitoring, application logging, and Sentry error alerting.

---

## 4. Scalability Readiness (SRS Section 5.2)

The deployment design must support future scaling by:

- Adding application server instances / Gunicorn workers.
- Scaling Celery workers horizontally or isolating background processing onto dedicated nodes.
- Database connection pooling (e.g., Supabase pooler / PgBouncer) and database resource upgrades.
- Expanding Backblaze B2 storage capacity as media volumes grow.

---

## 5. Backup & Recovery Strategy (SRS Section 12.3)

The production setup must maintain and verify:

1. **Database Backups:** Automated scheduled Supabase PostgreSQL backups.
2. **Configuration Backups:** Secure backups of critical application configurations and environment manifests (encrypted/off-repo).
3. **Media-Storage Recovery:** Backblaze B2 recovery procedures (versioning/retention).
4. **Backup Verification:** Periodic restoration drills verifying backups are usable.
5. **Documented Restoration Procedures:** Step-by-step runbooks for recovering database, configuration, and media assets.

---

## 6. Pending Deployment Decisions (`PENDING OWNER APPROVAL`)

1. Hostinger VPS sizing (CPU/RAM/disk) and single-node vs. multi-node worker separation for initial launch.
2. Production domain name, subdomain layout (e.g., `api.<domain>` vs. path-based `/api/`), and SSL certificate mode between Cloudflare and Nginx.
3. CI/CD pipeline details (GitHub Actions workflow, staging environment requirement, rollback strategy).
4. Log aggregation/retention policy and uptime alerting tool alongside Sentry.
5. Exact RPO/RTO targets and backup retention schedule.
