"""Makes the published site: the name of the information officer, which the law wants in the PAIA manual, comes from a secret and never stands in this project."""
import os, pathlib, shutil, sys
SRC, OUT = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
MARK = b"{{INFORMATION_OFFICER}}"
name = os.environ.get("INFORMATION_OFFICER", "").strip().encode("utf-8")
if len(name) < 5:
    sys.exit("the secret INFORMATION_OFFICER is empty: nothing is published")
shutil.copytree(SRC, OUT, ignore=lambda d, n: [x for x in n if pathlib.Path(d).resolve() == SRC and x in (".git", ".github")])
done = 0
for f in OUT.rglob("*"):
    if f.is_file():
        b = f.read_bytes()
        if MARK in b:
            f.write_bytes(b.replace(MARK, name)); done += 1
        elif b"{{" in b and f.suffix == ".html":
            sys.exit("an unknown mark is left in " + str(f.relative_to(OUT)))
if done != 2:
    sys.exit("the mark was expected in 2 pages and stands in %d" % done)
print("built %d files, the name put in %d" % (sum(x.is_file() for x in OUT.rglob("*")), done))
