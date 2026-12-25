"""Generate the standalone offline web edition from canonical JSON."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parent
def build():
    data = json.loads((ROOT / "data/provinces.json").read_text(encoding="utf-8"))
    template = (ROOT / "web/template.html").read_text(encoding="utf-8")
    assert template.count("__DATA__") == 1 and template.count("__GEO_JS__") == 1
    html = template.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"))
    html = html.replace("__GEO_JS__", (ROOT / "web/geo.js").read_text(encoding="utf-8"))
    out = ROOT / "index.html"
    if not out.exists() or out.read_text(encoding="utf-8") != html:
        out.write_text(html, encoding="utf-8")
    return out
if __name__ == "__main__":
    print(build())
