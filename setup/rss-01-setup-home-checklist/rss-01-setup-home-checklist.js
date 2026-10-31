// @ts-check
/**
 * RSS-01 – Setup Home (checklist). Shows what is set up and what is missing, one card per setup screen, with a progress ring,
 * the warnings found in the data, and two reports: the setup checklist (RSS-O01) and the setup change audit (RSS-O06).
 */
import { bootPage } from "/js/core/shell.js";
import { h } from "/js/core/dom.js";
import { screenUrl, isBuilt } from "/js/core/screens.js";
import { formatDate } from "/js/core/format.js";
import { statusLabel } from "/js/domain/setup-checks.js";
import { setup } from "/js/services/index.js";
import { pageHeader, card, errorState, skeleton } from "/js/components/display.js";
import { icon } from "/js/components/icons.js";
import { button } from "/js/components/button.js";
import { dataTable } from "/js/components/table.js";
import { openExportOptions } from "/js/components/export-options.js";

const { main } = await bootPage();

/** Same order as the sidebar. */
const GROUPS = ["Property", "Rates & availability", "Policies", "Distribution", "Lists & codes", "Documents & payments", "People"];
const PILL = /** @type {const} */ ({ done: ["ready", "check-circle"], attention: ["dirty", "alert"], "not-started": ["ooo", "clock"] });
const FILTERS = /** @type {const} */ ([["all", "All steps"], ["attention", "Needs attention"], ["not-started", "Not started"], ["done", "Done"]]);

/** @type {Awaited<ReturnType<typeof setup.getSetupStatus>> | null} */
let report = null;
let filter = "all";

const body = h("div", { class: "sh__body" });
main.append(
  pageHeader({
    title: "Setup Home", code: "RSS-01", description: "What is ready for taking bookings, and what still needs your attention.",
    breadcrumb: [{ label: "Home", href: "/" }, { label: "Reservation Setup" }, { label: "Setup Home" }],
  }),
  body,
);

/** @param {import("/js/domain/setup-checks.js").StepStatus} status */
function pill(status) {
  const [cls, ic] = PILL[status];
  return h("span", { class: `pill pill--${cls}`, dataset: { status } }, icon(ic, { size: 14 }), statusLabel(status));
}

/** Link to a setup screen; screens that are not built yet open the “Coming next” page. @param {string} code @param {string} label */
function screenLink(code, label) {
  return h("a", { class: "btn", href: screenUrl(code), dataset: { leadsTo: code }, attrs: { "data-placeholder": isBuilt(code) ? null : "" } }, label, icon("chevron-right", { size: 16 }));
}

function hero() {
  if (!report) return h("div");
  const t = report.totals;
  const complete = t.percent === 100 && t.attention === 0;
  const total = Math.max(1, t.done + t.attention + t.notStarted);
  const ring = h("div", { class: "sh__ring", attrs: { role: "img", "aria-label": `${t.percent} percent of required setup is done` }, style: `--pct:${t.percent}` },
    h("div", { class: "sh__ring-text" }, h("span", { class: "sh__ring-num num" }, `${t.percent}%`), h("span", { class: "sh__ring-sub" }, "ready")));
  ring.style.setProperty("--pct", String(t.percent));
  /** @param {string} cls @param {string} ic @param {number} n @param {string} label */
  const stat = (cls, ic, n, label) => h("li", { class: `sh__stat sh__stat--${cls}` },
    h("span", { class: "sh__stat-ic", attrs: { "aria-hidden": "true" } }, icon(ic, { size: 18 })),
    h("span", { class: "sh__stat-txt" }, h("b", { class: "num" }, String(n)), h("span", {}, label)));
  const bar = h("div", { class: "sh__bar", attrs: { role: "img", "aria-label": `${t.done} done, ${t.attention} need attention, ${t.notStarted} not started` } },
    h("span", { class: "sh__bar-done", style: `flex:${t.done / total}` }), h("span", { class: "sh__bar-warn", style: `flex:${t.attention / total}` }), h("span", { class: "sh__bar-todo", style: `flex:${t.notStarted / total}` }));
  // redesign (user 2026-10-27): dark progress band (ring, status, mix bar with legend, three stat tiles) over a light strip with the step filters
  const legend = h("ul", { class: "sh__legend" },
    h("li", { class: "sh__legend--done" }, `${t.done} done`), h("li", { class: "sh__legend--warn" }, `${t.attention} need attention`), h("li", { class: "sh__legend--todo" }, `${t.notStarted} not started`));
  return card({ class: "sh__hero" },
    h("div", { class: "sh__hero-main" },
      ring,
      h("div", { class: "sh__hero-text" },
        h("span", { class: "sh__kicker" }, icon("sliders", { size: 14 }), "Reservation setup"),
        h("h2", {}, complete ? h("span", { class: "sh__done-mark", attrs: { "aria-hidden": "true" } }, icon("check", { size: 16 })) : null, complete ? "Setup is complete" : `${t.requiredDone} of ${t.required} required steps are done`),
        h("p", {}, complete
          ? "Every required step is done and no warnings were found. You can start taking bookings."
          : report.warnings.length ? `${report.warnings.length} thing${report.warnings.length === 1 ? "" : "s"} to look at. Start with the warnings below.` : "Open a step to finish it."),
        bar, legend),
      h("ul", { class: "sh__stats" }, stat("done", "check-circle", t.done, "Done"), stat("warn", "alert", t.attention, "Needs attention"), stat("todo", "clock", t.notStarted, "Not started"))),
    h("div", { class: "sh__hero-foot" }, h("span", { class: "sh__foot-k" }, "Show"), filters(), h("span", { class: "sh__foot-n" }, `${t.done + t.attention + t.notStarted} steps · ${t.required} required`)));
}

function warningsCard() {
  if (!report?.warnings.length) return null;
  return card({ class: "sh__warnings", title: "Warnings", description: "Found by checking your setup data. Fix these before they affect a booking." },
    h("ul", {}, report.warnings.map((w) => h("li", {}, icon("alert", { size: 16 }), h("span", {}, w.text), h("a", { href: screenUrl(w.code), dataset: { leadsTo: w.code }, attrs: { "data-placeholder": isBuilt(w.code) ? null : "" } }, `Open ${w.code}`)))));
}

function filters() {
  const counts = /** @type {Record<string, number>} */ ({ all: report?.steps.length ?? 0, attention: report?.totals.attention ?? 0, "not-started": report?.totals.notStarted ?? 0, done: report?.totals.done ?? 0 });
  return h("div", { class: "sh__filters", attrs: { role: "group", "aria-label": "Show steps" } },
    FILTERS.map(([key, label]) => h("button", { class: "sh__chip", type: "button", attrs: { "aria-pressed": String(filter === key) }, onclick: () => { filter = key; paint(); } },
      label, h("span", { class: "tabs__count" }, String(counts[key])))));
}

function steps() {
  const wrap = h("div", { class: "sh__steps" });
  for (const group of GROUPS) {
    const list = (report?.steps ?? []).filter((s) => s.group === group && (filter === "all" || s.status === filter));
    if (!list.length) continue;
    wrap.append(h("section", { class: "sh__group", dataset: { group } },
      h("h2", {}, group),
      h("ul", { class: "sh__grid" }, list.map((s) => h("li", {},
        card({ class: "sh__step card--lift" },
          h("div", { class: "sh__step-top" }, h("span", { class: "code-chip" }, s.code), pill(s.status)),
          h("h3", {}, s.title),
          h("p", { class: "sh__summary" }, s.summary),
          h("p", { class: "sh__why" }, s.why),
          s.warnings.length ? h("ul", { class: "sh__warn" }, s.warnings.map((w) => h("li", {}, w))) : null,
          h("div", { class: "sh__open" }, screenLink(s.code, s.status === "not-started" ? "Start" : s.status === "attention" ? "Fix" : "Review"),
            s.optional ? h("span", { class: "sh__opt" }, "Optional") : null,
            isBuilt(s.code) ? null : h("span", { class: "sh__soon" }, "Opens in an upcoming build step"))))))));
  }
  if (!wrap.children.length) wrap.append(h("p", {}, "No steps match this filter."));
  return wrap;
}

/** RSS-O01 – the checklist as a printable report. */
function checklistReport() {
  const rows = (report?.steps ?? []).map((s) => ({ code: s.code, step: s.title, group: s.group, status: statusLabel(s.status), summary: s.summary, warnings: s.warnings.join(" ") || "–", optional: s.optional ? "Optional" : "Required" }));
  const columns = [
    { key: "code", label: "Code" }, { key: "step", label: "Step" }, { key: "group", label: "Group" }, { key: "optional", label: "Required?" },
    { key: "status", label: "Status" }, { key: "summary", label: "What was found" }, { key: "warnings", label: "Warnings" },
  ];
  return h("section", { class: "card", dataset: { code: "RSS-O01" }, attrs: { "aria-labelledby": "rss-o01-title" } },
    h("header", { class: "card__head" },
      h("div", {}, h("h2", { class: "card__title", attrs: { id: "rss-o01-title" } }, "Setup checklist report"), h("p", { class: "card__desc" }, `Status of every setup step on ${formatDate(report?.asOf ?? "", "long")}.`)),
      button({ label: "Export or print", icon: "printer", onclick: async () => { await openExportOptions({ title: "Setup checklist", fileName: "setup-checklist", columns, rows }); } })),
    h("div", { class: "sh__scroll" }, h("table", { class: "sh__report-table" },
      h("caption", { class: "visually-hidden" }, "Setup checklist"),
      h("thead", {}, h("tr", {}, ["Code", "Step", "Status", "What was found"].map((c) => h("th", { scope: "col" }, c)))),
      h("tbody", {}, rows.map((r) => h("tr", {}, h("td", {}, r.code), h("td", {}, r.step), h("td", {}, r.status), h("td", {}, r.summary)))))));
}

/** RSS-O06 – every audited change to setup data. */
function auditReport() {
  const box = h("div", {}, skeleton({ lines: 4 }));
  const section = h("section", { class: "card", dataset: { code: "RSS-O06" }, attrs: { "aria-labelledby": "rss-o06-title" } },
    h("header", { class: "card__head" }, h("div", {}, h("h2", { class: "card__title", attrs: { id: "rss-o06-title" } }, "Setup change audit report"), h("p", { class: "card__desc" }, "Who changed what in Reservation Setup, newest first."))),
    box);
  setup.listSetupChanges({ limit: 1000 }).then(({ items }) => {
    const areas = [...new Map(items.map((i) => [i.screen, i.entityLabel])).keys()].sort();
    box.textContent = "";
    box.append(dataTable({
      id: "rss-o06-changes", label: "Setup changes", rows: items, pageSize: 10, exportName: "setup-change-audit", sort: { key: "at", dir: "desc" },
      searchPlaceholder: "Search changes, people or records…",
      filters: [{ key: "screen", label: "Setup screen", options: areas.map((a) => ({ value: a, label: a })), match: (row, v) => row.screen === v }],
      columns: [
        { key: "at", label: "When", sortable: true, text: (r) => new Date(r.at).toLocaleString("en-IN", { day: "2-digit", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }) },
        { key: "userName", label: "Who", sortable: true },
        { key: "entityLabel", label: "What", sortable: true },
        { key: "entityId", label: "Record" },
        { key: "action", label: "Action", sortable: true },
        { key: "what", label: "Change" },
        { key: "screen", label: "Screen", hidden: true },
      ],
      empty: { title: "No setup changes yet", message: "Changes to rooms, rates, taxes, policies and users appear here." },
    }).el);
  }).catch(() => { box.textContent = ""; box.append(errorState({ onRetry: () => location.reload(), headingLevel: 3 })); });
  return section;
}

/** @type {HTMLElement | null} */
let reports = null;

function paint() {
  body.textContent = "";
  // the reports are built once (the audit table loads its own data); filtering only redraws the cards
  reports ??= h("div", { class: "sh__reports" }, h("h2", { class: "visually-hidden" }, "Reports"), checklistReport(), auditReport());
  body.append(...[hero(), warningsCard(), steps(), reports].filter(/** @returns {n is Node} */ (n) => n !== null));
}

async function load() {
  body.textContent = "";
  body.append(skeleton({ block: true, height: 160 }));
  try {
    report = await setup.getSetupStatus();
    reports = null;
    paint();
  } catch {
    body.textContent = "";
    body.append(errorState({ onRetry: () => void load(), headingLevel: 2 }));
  }
  document.body.dataset.ready = "1";
}

await load();
