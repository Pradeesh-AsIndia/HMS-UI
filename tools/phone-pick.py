"""tools/phone-pick.py <listfile> <per_module> <module> [<module> ...]
Writes a list of screen URLs for tools/phone-shots.mjs: per_module screens spread evenly over each module folder
(index pages only). Use "all" as the module to take every module of the project.

tools/phone-pick.py <listfile> <count> random [seed]   – count screens chosen at random over the whole project."""
import glob, os, random, sys

SKIP = {"docs", "tools", "dev-tools", "assets", "css", "js", "PMS_Claude_Code_Build_Prompts", ".git", ".claude", ".vscode"}
out_file, per = sys.argv[1], int(sys.argv[2])
mods = sys.argv[3:]
lines = []
if mods and mods[0] == "random":
    random.seed(int(mods[1]) if len(mods) > 1 else 1)
    fs = [f for m in sorted(os.listdir(".")) if os.path.isdir(m) and m not in SKIP for f in glob.glob(m + "/*/index.html")]
    random.shuffle(fs)
    for f in fs[:per]:
        lines.append("/" + f.replace(os.sep, "/")[: -len("index.html")])
else:
    if mods == ["all"]:
        mods = sorted(d for d in os.listdir(".") if os.path.isdir(d) and d not in SKIP)
    for m in mods:
        fs = sorted(glob.glob(m + "/*/index.html"))
        if not fs:
            continue
        pick = fs if len(fs) <= per else [fs[int(i * len(fs) / per)] for i in range(per)]
        lines.append("# " + m)
        for f in pick:
            lines.append("/" + f.replace(os.sep, "/")[: -len("index.html")])
open(out_file, "w", encoding="utf-8").write("\n".join(lines))
print(len([l for l in lines if not l.startswith("#")]), "pages")
