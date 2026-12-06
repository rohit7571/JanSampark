# Background Processing (Celery & Redis) — JanSampark

- **Source of Truth:** [SRS.md](./SRS.md) (Sections 5.1, 5.2, 6.2, 8, 12.1)

Celery, Redis, and Celery Beat execute all heavy, bulk, scheduled, and external-provider workloads asynchronously so API requests remain fast and non-blocking.

---

## 1. Architecture Overview

- **Celery:** Distributed task queue executing asynchronous background jobs across dedicated worker processes.
- **Redis:** Serves dual roles as the **Celery message broker** and **application cache** (SRS Section 6.2). *(Result backend usage/persistence settings `PENDING OWNER APPROVAL`.)*
- **Celery Beat:** Periodic and scheduled task runner for scheduled communication campaigns, reminders, and recurring synchronization/maintenance tasks.

```mermaid
flowchart LR
    API["Django REST API"] -->|"Enqueue Task"| Redis["Redis Broker"]
    Beat["Celery Beat\n(Scheduled Jobs)"] -->|"Trigger Periodic Tasks"| Redis
    Redis --> Q1["sms_queue"]
    Redis --> Q2["rcs_queue"]
    Redis --> Q3["email_queue"]
    Redis --> Q4["calling_queue"]
    Redis --> Q5["media_queue"]
    Redis --> Q6["reports_queue"]
    Redis --> Q7["notifications_queue"]
    Q1 & Q2 & Q3 & Q4 & Q5 & Q6 & Q7 --> Workers["Celery Workers"]
    Workers --> Providers["External Providers / B2 / Supabase"]
```

---

## 2. Celery Responsibilities (SRS Section 8.1)

1. Bulk SMS processing.
2. RCS message processing.
3. Bulk email processing.
4. Automated calling jobs.
5. Scheduled communication.
6. CSV/Excel imports (contacts and geographical data).
7. Media processing.
8. Report generation (PDF, Excel, CSV exports).
9. Notification processing (in-app, email, push).

---

## 3. Proposed Logical Queue Structure (SRS Section 8.2)

| Queue Name | Assigned Workload |
|---|---|
| `sms_queue` | Bulk SMS dispatch, retries, and SMS delivery-status sync |
| `rcs_queue` | Bulk RCS message dispatch and status tracking |
| `email_queue` | Bulk and transactional email dispatch and bounce/delivery sync |
| `calling_queue` | Automated voice calling campaign execution and call status sync |
| `media_queue` | Media validation, processing, and storage-related async tasks |
| `reports_queue` | Analytical report generation and PDF/Excel/CSV export jobs |
| `notifications_queue` | In-app, email, and supported push notification dispatch |

*(Note: Queue assignment for CSV/Excel contact and geographical imports — dedicated queue vs. shared/default queue — is `PENDING OWNER APPROVAL`.)*

---

## 4. Reliability, Compliance & Processing Controls (SRS Section 8.3)

All background tasks must implement:

- **Task Retries & Retry Limits:** Automatic retries with configurable backoff and maximum retry caps for transient failures.
- **Failure Tracking:** Persist permanent/terminal failures with error reasons and expose counts on the Communication Dashboard.
- **Duplicate Prevention:** Idempotency controls to prevent sending duplicate messages or importing duplicate records on task retries.
- **Provider Rate-Limit Handling:** Respect external SMS, RCS, Voice, and Email provider throughput/rate limits (throttling, batching, backoff).
- **Delivery-Status Synchronization:** Sync provider callbacks/webhooks and polling results into `delivery_reports` and channel message tables.
- **Processing Logs & Task Monitoring:** Structured task logs, Sentry error capture, and worker health/queue monitoring.
- **Consent & Regulatory Enforcement:** Before sending any communication, tasks must re-verify recipient consent (`contact_consent_records`), exclude suppressed/opted-out contacts (`communication_suppressions`), and honor provider/regulatory rules (e.g., DLT, calling hours).

---

## 5. Scalability & Pending Decisions

- **Scalability (SRS Section 5.2):** Architecture must allow adding Celery workers and separating background-processing infrastructure as communication workloads grow.
- **Pending Decisions (`PENDING OWNER APPROVAL`):**
  1. Retry backoff schedules, max retry counts, and dead-letter handling policies per queue.
  2. Batch sizes and rate-limit thresholds (dependent on chosen communication providers).
  3. Dedicated import queue vs. `default` queue for CSV/Excel contact and geographical imports.
  4. Worker monitoring tooling (e.g., Flower / Prometheus / Sentry Celery integration).
