import json,re,unittest
from pathlib import Path
from build import build
ROOT=Path(__file__).resolve().parents[1]
class AtlasData(unittest.TestCase):
 def test_records(self):
  data=json.loads((ROOT/"data/provinces.json").read_text())
  self.assertEqual(len(data),34)
  self.assertEqual(len({p["name"] for p in data}),34)
  self.assertEqual(sum(len(p["events"]) for p in data),69)
  for p in data:
   self.assertTrue(p["abbr"] and p["origin"] and len(p["story"])>=40 and p["story_en"] and p["events"] and len(p["sources"])>=2)
 def test_build(self):
  old=(ROOT/"index.html").read_bytes()
  self.assertEqual(old,build().read_bytes())
  self.assertNotIn(b"__GEO_JS__",old)
  self.assertNotIn(b"__DATA__",old)
 def test_online_page_has_mobile_and_atlas(self):
  page=(ROOT/"index.html").read_text()
  for keyword in ["viewport","加载真实地图","历史时代索引","map-stage","chronicle","source-links"]:
   self.assertIn(keyword,page)
if __name__=="__main__":unittest.main()
