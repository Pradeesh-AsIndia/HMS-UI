"""Click round 2026-11-05, part 4: a form that only reloads its own page shows nothing to the user, and drops them
on the first tab. Each submit button of such a form becomes a link:
   filter and report forms -> #flow-filter (says the list would narrow in the live system)
   every other form        -> #flow-done
A link does not reload, so the open tab and the typed values stay. Idempotent.
usage: python docs/flow-audit/scripts/fix_saves.py [--dry]"""
import collections
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[3]
SKIP_TOP = {"docs", "tools", "js", "css", "assets", "dev-tools", "PMS_Claude_Code_Build_Prompts", ".git", ".claude", ".vscode", "node_modules"}
TAG = re.compile(r"<svg.*?</svg>|<[^>]+>|\s+", re.S)
HEAD = '<div class="modal modal--sm" id="{i}" data-flow="{i}" role="dialog" aria-modal="true" aria-labelledby="{i}-t"><a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="{i}-t">{t}</h2></div><a class="modal__close" href="#" aria-label="Close"></a></div><div class="modal__body"><p class="field__hint">{b}</p></div><div class="modal__foot"><a class="btn btn--primary" href="#">OK</a></div></div></div>'
DONE = HEAD.format(i="flow-done", t="Done", b="The action is recorded with your name and the time. In the live system this saves the entry and updates the screens that read it.")
FILTER = HEAD.format(i="flow-filter", t="Filter applied", b="In the live system the list now shows only what matches your choices. The demo rows stay as they are until the system is connected.")
FILE = HEAD.format(i="flow-file", t="File ready", b="In the live system your file opens here to print or save, and the export is logged with your name and the time.")
FILTER_FORM = re.compile(r"\bhfilter\b|-rep\b|-rf\b|\brl-f\b|\brep\b")
FILTER_LABEL = re.compile(r"^(Apply|Run|Run report|Show|Filter|Search|Go|View|Refresh)$", re.I)
FILE_LABEL = re.compile(r"^(Print|Print / PDF|PDF|Excel|Export|Export PDF|Export Excel|Download|Download PDF|Download Excel|Download grid|Download the grid|Download template|Download the template|Download CSV template)$", re.I)


def pages():
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT)
        if rel.parts[0] in SKIP_TOP or len(rel.parts) < 2 or "scenes" in rel.parts or "coming-next" in rel.as_posix() or "cm-07" in rel.as_posix():
            continue
        yield f, rel.as_posix()


def own_page(action, rel):
    """True when the action (no fragment) is this very page."""
    if action is None or action in ("", "#", "?"):
        return True
    if "#" in action:
        a = action.split("#", 1)
        if a[1]:
            return False
        action = a[0]
    action = action.split("?")[0]
    if not action:
        return True
    if not action.startswith("/"):
        return action in ("./", "index.html" if rel.endswith("/index.html") else rel.rsplit("/", 1)[1])
    a = action.strip("/")
    return a == rel or a + "/index.html" == rel


def main():
    dry = "--dry" in sys.argv
    st = collections.Counter()
    labels = collections.Counter()
    missing = collections.Counter()
    ex = {}
    for f, rel in pages():
        t = f.read_text(encoding="utf-8", errors="replace")
        if 'type="module"' in t:
            continue
        i = t.find("<main")
        if i < 0:
            continue
        head, body = t[:i], t[i:]
        ids = set(re.findall(r'\bid="([^"]+)"', t))
        need = set()

        def do_button(m, target, cl_extra=""):
            at, inner = m.group(1), m.group(2)
            ty = re.search(r'\btype="(\w+)"', at)
            if (ty.group(1) if ty else "submit") != "submit" or re.search(r"formaction|\bdisabled\b", at):
                return m.group(0)
            txt = TAG.sub(" ", inner).strip()
            labels[(target, txt[:34])] += 1
            ex.setdefault((target, txt[:34]), rel)
            st[target] += 1
            need.add(target)
            cl = re.search(r'class="([^"]*)"', at)
            lab = re.search(r'aria-label="[^"]*"|title="[^"]*"', at)
            extra = (" " + lab.group(0)) if lab else ""
            return f'<a class="{cl.group(1) if cl else "btn"}" href="#{target}"{extra}>{inner}</a>'

        def do_form(m):
            at, inner = m.group(1), m.group(2)
            action = re.search(r'\baction="([^"]*)"', at)
            act = action.group(1) if action else None
            # a form posting to a pop-up that does not exist
            if act and "#" in act and own_page(act.split("#")[0] or None, rel):
                fr = act.split("#", 1)[1]
                if fr and fr not in ids:
                    missing[(rel, act)] += 1
            if not own_page(act, rel):
                return m.group(0)
            cl = re.search(r'class="([^"]*)"', at)
            filt = bool(cl and FILTER_FORM.search(cl.group(1)))

            def b(x):
                txt = TAG.sub(" ", x.group(2)).strip()
                return do_button(x, "flow-filter" if filt or FILTER_LABEL.match(txt) else "flow-done")

            return f"<form{at}>" + re.sub(r"<button\b([^>]*)>(.*?)</button>", b, inner, flags=re.S) + "</form>"

        nb = re.sub(r"<form\b([^>]*)>(.*?)</form>", do_form, body, flags=re.S)

        def rel_file(m):
            txt = TAG.sub(" ", m.group(3)).strip()
            if not FILE_LABEL.match(txt):
                return m.group(0)
            st["flow-file"] += 1
            need.add("flow-file")
            return f'<a{m.group(1)}href="#flow-file"{m.group(2)}>{m.group(3)}</a>'

        nb = re.sub(r'<a\b([^>]*?)href="#flow-done"([^>]*)>(.*?)</a>', rel_file, nb, flags=re.S)
        for tid, html in (("flow-done", DONE), ("flow-filter", FILTER), ("flow-file", FILE)):
            if tid in need and f'id="{tid}"' not in nb:
                k = nb.rfind("</main>")
                if k < 0:
                    continue
                nb = nb[:k] + html + nb[k:]
        n = head + nb
        if n != t:
            st["pages"] += 1
            if not dry:
                f.write_text(n, encoding="utf-8", newline="")
    print(dict(st))
    print("forms posting to a pop-up that does not exist:", sum(missing.values()), list(missing.items())[:25])
    for k, v in labels.most_common(90 if dry else 0):
        print(v, k, ex[k])


if __name__ == "__main__":
    main()
