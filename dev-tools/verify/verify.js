// @ts-check
/** dev-tools/verify – runs the screen verification harness and shows a green / red report + JSON in <pre id="results">. */
import { verifyScreen, selectEntries, coverage } from "/js/verify/harness.js";
import { h, $ } from "/js/core/dom.js";
import { initBasicChrome } from "/js/core/shell.js";
import { currentUser, setSession } from "/js/core/auth.js";
import { useTestSession } from "/js/verify/harness.js";

initBasicChrome();

// the pages under test need somebody signed in; the previous session is put back afterwards
const previousSession = currentUser();
useTestSession();
const qs = new URLSearchParams(location.search);
const report = $("#report");
const host = $("#frames");

const entries = selectEntries(qs);
report.textContent = "";

if (!entries.length) {
  report.append(h("p", { class: "report__meta" }, "Nothing to verify for this selection. Use ?screen=RS-05, ?stage=04 or ?all=1."));
}

/** @type {import("/js/verify/harness.js").ScreenResult[]} */
const results = [];
for (const entry of entries) {
  report.append(h("p", { class: "report__meta", id: "progress" }, `Verifying ${entry.code} ${entry.name}…`));
  try {
    results.push(await verifyScreen(entry, host));
  } catch (err) {
    // a crash inside one screen's check must not stop the whole run
    results.push({ code: entry.code, name: entry.name, page: entry.page, status: "fail", ms: 0, checks: [{ name: "the check itself ran without crashing", ok: false, detail: String(/** @type {any} */ (err)?.stack ?? err).slice(0, 400) }] });
  }
  $("#progress").remove();
}

const pass = results.filter((r) => r.status === "pass").length;
const fail = results.filter((r) => r.status === "fail").length;
const notBuilt = results.filter((r) => r.status === "not-built").length;
const cov = coverage(results);

report.append(
  h("p", { class: fail ? "report__summary report__summary--fail" : "report__summary report__summary--pass", attrs: { role: "status" } },
    fail ? `${fail} screen${fail > 1 ? "s" : ""} failed` : `${pass} screen${pass === 1 ? "" : "s"} verified`,
    notBuilt ? ` · ${notBuilt} not built yet` : ""),
  h("p", { class: "report__meta" },
    `Inventory built: ${Object.entries(cov.total).map(([k, v]) => `${k} ${cov.built[/** @type {keyof typeof cov.built} */ (k)]}/${v}`).join(" · ")}`)
);

for (const r of results) {
  const bad = r.checks.filter((c) => !c.ok);
  report.append(
    h("section", { class: "report__group", dataset: { screen: r.code, status: r.status } },
      h("h2", {}, `${r.status === "pass" ? "✓" : r.status === "fail" ? "✗" : "–"} ${r.code} · ${r.name} `,
        h("span", { class: "report__meta" }, r.status === "not-built" ? "not built yet" : `${r.checks.length - bad.length}/${r.checks.length} checks · ${r.ms} ms`)),
      h("ul", {}, r.checks.map((c) =>
        h("li", { class: c.ok ? "report__item report__item--pass" : "report__item report__item--fail" },
          `${c.ok ? "✓" : "✗"} ${c.name}`,
          !c.ok && c.detail ? h("div", { class: "report__error" }, c.detail) : null))))
  );
}

report.append(
  h("pre", { id: "results", hidden: true },
    JSON.stringify({ ok: fail === 0, pass, fail, notBuilt, coverage: cov, screens: results.map((r) => ({ code: r.code, status: r.status, failed: r.checks.filter((c) => !c.ok) })) }))
);
setSession(previousSession);
document.body.dataset.done = "1";
