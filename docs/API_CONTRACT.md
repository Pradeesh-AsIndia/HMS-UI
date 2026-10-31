# API Contract (for the backend team)

Every service function the frontend uses becomes an endpoint here: method, path, query, request body, response, errors, permission.
Written as screens are built; exported to `openapi.yaml` in Stage 10.

Conventions
- JSON over HTTPS, base path `/api/v1`. Money is **integer paise**. Dates are `YYYY-MM-DD` strings (hotel business date, no timezone).
- Errors: `{ "code": "VALIDATION" | "NOT_FOUND" | "FORBIDDEN" | "SOLD_OUT" | …, "message": "plain English", "fields": { "field": "message" } }`.
- Every write is audited (user, time, entity, old → new) and emits an event.

## System

| Service function | Method & path | Request | Response | Errors | Permission |
|---|---|---|---|---|---|
| `system.getProperty()` | `GET /property` | – | `Property` | – | any signed-in user |
| `system.getBusinessDate()` | `GET /business-date` | – | `{ "businessDate": "YYYY-MM-DD" }` | – | any signed-in user |
| `system.setBusinessDate(iso)` | `PUT /business-date` | `{ "businessDate": "YYYY-MM-DD" }` | `{ "businessDate": "YYYY-MM-DD" }` | `VALIDATION` | Admin (demo/dev only) |
| `system.resetData()` | `POST /dev/reset` | – | `204` | – | Admin (demo/dev only – not in production) |

*(`system.getCounter` / `bumpCounter` / `storageInfo` exist only for the Stage 00 welcome page and the developer panel and have no production endpoint.)*

## Notifications (top-bar bell, CM-P03 panel, sidebar badges)

| Service function | Method & path | Request | Response | Errors | Permission |
|---|---|---|---|---|---|
| `notifications.listNotifications()` | `GET /notifications` | – | `Notification[]` newest first: `{ id, kind: "approval" or "alert" or "reminder", title, body, at (ISO date-time), read, href? }` | – | any signed-in user (own notifications only) |
| `notifications.markNotificationRead(id)` | `POST /notifications/{id}/read` | – | `204` | `NOT_FOUND` | owner |
| `notifications.markAllNotificationsRead()` | `POST /notifications/read-all` | – | `204` | – | owner |
| `notifications.navCounts()` | `GET /notifications/counts` | – | `{ unread, approvals, arrivals }` (arrivals = arrivals due today; placeholder until reservations exist) | – | any signed-in user |

Real-time: the backend should push `notification.changed` (WebSocket / SSE) so the bell and badges update without polling.

## System / developer tools (demo only – not part of production)

| Service function | Method & path | Request | Response | Errors | Permission |
|---|---|---|---|---|---|
| `system.resetData({ aroundDate? })` | `POST /dev/reset` | `{ "aroundDate": "YYYY-MM-DD" }` optional | `204` | `VALIDATION` | Admin (demo / dev only) |
| `system.getDataSummary()` | `GET /dev/summary` | – | `{ counts: { collection: n }, bytes }` | – | Admin (demo / dev only) |
| `system.checkDataIntegrity()` | `GET /dev/integrity` | – | `{ ok, records, issues: [{ rule, collection, id, message }] }` | – | Admin (demo / dev only) |

`notifications.navCounts()` is now computed from data: `unread` notifications, `approvals` = approval requests with status pending or escalated, `arrivals` = bookings arriving on the business date that are tentative, confirmed, guaranteed or checked in.
The shapes of all records the API will return are the types in `js/domain/models.js` (see `docs/DATA_MODEL.md`).

## Reservation Setup (RSS)

| Service function | Method & path | Request | Response | Errors | Permission |
|---|---|---|---|---|---|
| `setup.getSetupStatus()` | `GET /setup/status` | – | `{ asOf, steps: [{ code, title, group, why, optional, status: "done" or "attention" or "not-started", summary, warnings[] }], totals: { done, attention, notStarted, required, requiredDone, percent }, warnings: [{ code, title, text }] }` – computed by the server from the setup data for the hotel business date | – | `RSS-01.view` |
| `setup.listSetupChanges({ from?, to?, entity?, userId?, limit? })` | `GET /setup/changes?from=&to=&entity=&userId=&limit=` | dates `YYYY-MM-DD` inclusive | `{ items: [{ id, at, userId, userName, entity, entityLabel, screen, entityId, action, what }], total }` newest first; only audit entries for setup collections | – | `RSS-01.view` |

## Authentication, audit, approvals, search, backup (Stage 03)

| Service function | Method & path | Request | Response | Errors | Permission |
|---|---|---|---|---|---|
| `auth.*` (sign in, verify code / PIN, forgot / reset password, sign out) | `POST /auth/login`, `POST /auth/verify`, `POST /auth/forgot`, `POST /auth/reset`, `POST /auth/logout` | see `js/services/mock/auth.js` JSDoc | session `{ id, name, role, roleId, permissions[], propertyId }` | `INVALID_CREDENTIALS`, `LOCKED`, `INVALID_CODE` | public (sign-in), signed-in (sign-out) |
| `audit.listAudit({ entity?, entityId?, userId?, action?, from?, to?, limit?, offset?, related? })` | `GET /audit` | query | `{ items: AuditLog[], total }` newest first | – | `*.view` of the entity's screen |
| `approvals.*` (request, list, decide, escalate) | `POST /approvals`, `GET /approvals`, `POST /approvals/{id}/decision`, `POST /approvals/escalate` | see `js/services/mock/approvals.js` JSDoc | `ApprovalRequest` | `FORBIDDEN`, `NOT_FOUND`, `VALIDATION` | request: any signed-in; decide: `RS-20.approve` and above the limit chain |
| `search.search({ q, perKind? })` | `GET /search?q=&perKind=` | q at least 2 characters | `{ query, total, groups: { booking, guest, room, account, enquiry } }` hits hidden when the user lacks `<screen>.view` | `VALIDATION` | `CM-02.view` |
| `backup.*` (status, run, restore) | `GET /backup`, `POST /backup`, `POST /backup/restore` | – | `{ at, businessDate, bytes, records }` | – | Admin / GM |

