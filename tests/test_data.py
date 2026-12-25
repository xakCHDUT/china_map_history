import json
import re
import unittest
from pathlib import Path
from build import build

ROOT=Path(__file__).resolve().parents[1]
EXPECTED={
 "北京":"京","天津":"津","河北":"冀","山西":"晋","内蒙古":"内蒙古","辽宁":"辽","吉林":"吉","黑龙江":"黑",
 "上海":"沪","江苏":"苏","浙江":"浙","安徽":"皖","福建":"闽","江西":"赣","山东":"鲁","河南":"豫",
 "湖北":"鄂","湖南":"湘","广东":"粤","广西":"桂","海南":"琼","重庆":"渝","四川":"川/蜀","贵州":"贵/黔",
 "云南":"云/滇","西藏":"藏","陕西":"陕/秦","甘肃":"甘/陇","青海":"青","宁夏":"宁","新疆":"新","香港":"港","澳门":"澳","台湾":"台"
}
class DataTests(unittest.TestCase):
 def setUp(self):
  self.data=json.loads((ROOT/"data/provinces.json").read_text(encoding="utf-8"))
 def test_complete_abbreviations(self):
  self.assertEqual(len(self.data),34)
  self.assertEqual({p["name"]:p["abbr"] for p in self.data},EXPECTED)
 def test_sources_events_and_fields(self):
  for p in self.data:
   with self.subTest(p=p["name"]):
    for k in ("en","region","type","capital","kind","origin","capital_en","origin_en"): self.assertTrue(p[k].strip())
    self.assertTrue(p["events"])
    self.assertTrue(all(e["period"] and e["detail"] and e["period_en"] and e["detail_en"] for e in p["events"]))
    self.assertGreaterEqual(len(p["sources"]),2)
    self.assertTrue(all(s["url"].startswith("https://") and s["title"] for s in p["sources"]))
 def test_generated_file_is_reproducible(self):
  before=(ROOT/"index.html").read_bytes()
  self.assertEqual(build().read_bytes(),before)
  html=before.decode("utf-8")
  payload=re.search(r'<script id="dataset" type="application/json">(.*?)</script>',html,re.S).group(1)
  self.assertEqual(json.loads(payload),self.data)
 def test_tile_positions_unique_and_complete(self):
  js=(ROOT/"web/template.html").read_text(encoding="utf-8")
  slots=dict((name,(int(x),int(y))) for name,x,y in re.findall(r'([\u4e00-\u9fff]+):\[(\d+),(\d+)\]',js))
  self.assertEqual(set(slots),set(EXPECTED))
  self.assertEqual(len(set(slots.values())),34)
  self.assertTrue(all(1<=x<=7 and 1<=y<=9 for x,y in slots.values()))
if __name__=="__main__": unittest.main()
