# Background processes of Front Desk Setup and Front Desk – static effect and backend notes

These processes have **no screen of their own**. In this HTML + CSS-only prototype each one is shown by its **result** (a badge, a sample result pop-up, a toast, an alert, a log line) on the screens named below (brief B6). A backend team must implement the process itself. Status is also tracked in `docs/FD_BUILD_TRACKER.md` (rows `…-X…`).

| Code | Process | Runs when | What it does | Static effect shown in | Status |
|---|---|---|---|---|---|
| FDS-X01 | Door lock interface | Key requested | Encodes key cards with room and expiry | FDS-15 “Test connection” pop-up (FDS-P12) with a success result; key encode result on FD-P04 | Done |
| FDS-X02 | ID scanner interface | ID scanned | Reads ID / passport details into the form | FDS-16 device list and test pop-up; captured sample on FD-P01 | Done |
| FDS-X03 | Card terminal interface | Card payment | Sends amount, receives approval | FDS-12 card machines (“Integrated with PMS”); approval result on FD-P05 / FD-P14 | Done |
| FDS-X04 | Printer service | Print requested | Routes documents to the right printer | FDS-16 “Default for documents” per printer and test page result; print outputs | Done |
| FDS-X05 | Night audit scheduler | Audit time | Reminds the auditor and opens the console | FDS-20 audit time / earliest start; reminder banner on FD-01 and start step FD-21-1 | Done |
| FDS-X06 | Report distribution scheduler | Schedule | Sends reports to recipients | FDS-23 schedule list and the suggested schedules; “sent” log lines on FD-21-11 | Done |
| FDS-X07 | Setup audit logger | Every change | Records who changed which setting, old and new | “Change log” pop-up on every setup screen; “Recently changed” on FDS-01; FDS-O06 audit report | Done |
| FDS-X08 | Setup validation | FDS-01 opened / nightly | Finds missing or conflicting settings (e.g. charge code without finance mapping) | FDS-01 warnings list and “Run validation” result toast; warning banners on FDS-08, 16, 24, 29 | Done |
| FD-X01 | Room status sync | Check-in / out / move / status change | Updates room board and housekeeping status | FD-06 tiles, status-change pop-up FD-P33, toasts after check-in / check-out / move | Done |
| FD-X02 | Charge posting & tax engine | Any charge posted | Applies GST per charge code and routing to the right window | FD-08 charge lines with CGST / SGST split, window routing, FD-P09 posting result | Done |
| FD-X03 | GST invoice generator | Check-out / invoice request | Invoice number, GST split, place of supply | FD-15-3, FD-16, FD-O03 | Done |
| FD-X04 | Credit limit & high-balance monitor | Charges posted | Alerts when a balance passes the credit limit or pre-authorisation | FD-01 alert tile, FD-07 high-balance badge, FD-R09 | Done |
| FD-X05 | Form III 24-hour arrival reminder | Foreign / OCI guest checked in | Reminds until the arrival report is marked submitted | FD-20-1 countdown, FD-01 tile, notification list | Done |
| FD-X06 | Request escalation timer | Request not closed in time | Escalates per complaint / request type | FD-11 overdue / escalated badges and timeline | Done |
| FD-X07 | Wake-up reminder | Wake-up time | Alerts front desk; retries; escalates | FD-12-2 schedule states (due, retry 1, answered) | Done |
| FD-X08 | Guest message sender | Check-in / check-out / manual | Welcome, invoice, thank-you and feedback messages | FD-38 message log, FD-15-4, FD-O10 | Done |
| FD-X09 | Department notifier | Check-in / out / VIP / request | Informs housekeeping, F&B, engineering, security | Toast lines “Housekeeping informed” after actions; FD-38-1 | Done |
| FD-X10 | Night audit room & tax posting | Night audit process | Posts room, tax, fixed charges and packages | FD-21-10 pre-audit preview and process countdown pop-up FD-P54, result in FD-21-11 | Done |
| FD-X11 | Business date roll | Night audit finish | Moves the business date forward; locks the previous date | FD-21-11 result, FD-21-12 audit history | Done |
| FD-X12 | Morning report sender | After night audit | Flash and audit reports to managers | FD-21-11 “sent to” list, FD-R12 / FD-R13 | Done |
| FD-X13 | Reservation status update | Check-in / out / move / extend | Updates the reservation in the Reservation module | RS-07 links and “Checked-in” status in toasts (the Reservation pages are not changed) | Done |
| FD-X14 | Audit logger | Every change | Records user, time, old and new values | Folio history FD-08-5, FD-34, log lines on pop-ups | Done |
| FD-X15 | Form III departure reminder | Foreign / OCI guest checked out | Reminds until the departure report is marked submitted | FD-20-2 | Done |
| FD-X16 | Lost & found retention monitor | Daily | Lists items past retention for disposal | FD-23-1 “Past retention” filter / badges | Done |
| FD-X17 | Trace & log due alerts | Due time | Alerts owner / department; overdue to supervisor | FD-28-1, FD-27-1 due / overdue badges, FD-01 tiles | Done |
| FD-X18 | Queue room-ready notifier | Room marked ready | Alerts desk (and guest if chosen) for queued arrivals | FD-02-2 “Room ready” badge and notification line | Done |
| FD-X19 | Online check-in receiver | Guest submits online check-in | Adds the pre-registration to FD-29 | FD-29-1 list, FD-01 tile | Done |
| FD-X20 | Loyalty sync | Enrolment / stay attach / check-out | Sends membership and stay data to the loyalty programme | FD-31-2 loyalty log (sync result column) | Done |
| FD-X21 | Account posting export | Account posting | Sends daily totals to finance | FD-37-1 / FD-37-3 export result and history | Done |
| FD-X22 | E-invoice (IRP) connector | B2B invoice issued / cancelled | Gets IRN and QR; cancels IRN | FD-16-3 IRN status, FD-P59, QR on FD-O03 | Done |
| FD-X23 | Open-shift guard | Logout / payment action | Forces a shift open before payments and closes before logout | Banner on FD-P14 / FD-P23 / FD-P26 when no shift; logout warning in the user menu note; FD-18 | Done |

*What the backend must provide for every process:* a scheduler or event trigger as named in “Runs when”, an idempotent worker, an audit entry (FD-X14 / FDS-X07), and a notification (toast / alert / message) on success or failure.
