"""Small tests of the parts that must not fail silently. Run: python tools/test_tools.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check  # noqa: E402

B = chr(92)
blocks = build.journal_blocks("### a-001: one\nx\n#### Outcome\ny\n## General note\nz\n### b-001: two\nw\n### Before the attempt\nv")
assert "y" in blocks["a-001"] and "z" not in str(blocks), blocks
assert "v" in blocks["b-001"], blocks

private = [f"D:{B}songs{B}a.wav", "C:/Users/x", f"{B * 2}server{B}share{B}a", f"{B * 4}server{B * 2}share", "/mnt/d/songs", "/home/x/a", "at /Users/x"]
for p in private:
    assert check.BAD["local path"].search(p), p
    assert not check.BAD["local path"].search(build.clean(p)), (p, build.clean(p))
for p in ["https://example.org/home/page", f"{B}n{B}t", f"a{B * 2}b", "and/or", "1/2", "docs/media/x"]:
    assert not check.BAD["local path"].search(p), p
    assert build.clean(p) == p, p

assert check.supported("-0.561", {-0.5612}) and not check.supported("+0.561", {-0.561})
assert check.supported("0.56", {-0.561}) and not check.supported("0.57", {-0.561})
import importlib  # noqa: E402
import book  # noqa: E402
own = lambda k: "#" + k
for volume in ("1", "2"):
    sys.argv[1:] = [volume]
    importlib.reload(book)
    for key, title, svg, alts, md, folder in book.load():  # stops if a panel has no description or a link leads nowhere
        assert "<h" in book.html_of(md, folder, own, svg), title
print("OK")
