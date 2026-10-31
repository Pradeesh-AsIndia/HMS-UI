// @ts-check
/** dev-tools/tests – runs every test in js/test/ and shows the report. */
import { runAll, renderReport } from "/js/test/runner.js";
import "/js/test/index.js";
import { currentUser, setSession } from "/js/core/auth.js";

// some tests sign in; the person who opened this page is signed back in afterwards
const previousSession = currentUser();

const root = /** @type {HTMLElement} */ (document.getElementById("report"));
const results = await runAll();
root.textContent = "";
renderReport(results, root);
setSession(previousSession);
document.body.dataset.done = "1";
