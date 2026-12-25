"""Real SVG scene and selection regression. Supply downloaded provincial GeoJSON.
python tests/qt_geo_integration.py /path/to/100000_full.json [screenshot.png]
"""
from pathlib import Path
import json,sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QUrl,QTimer
from PyQt5.QtWebEngineWidgets import QWebEngineView,QWebEnginePage,QWebEngineSettings
ROOT=Path(__file__).resolve().parents[1]
src=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
app=QApplication([])
errors=[]
class TestPage(QWebEnginePage):
    def javaScriptConsoleMessage(self,level,message,line,source):
        if int(level)>=2: errors.append(f"{line}: {message}")
view=QWebEngineView()
view.setPage(TestPage(view))
view.settings().setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls,True)
view.resize(1440,900)
status=1
def check(val):
    global status
    assert val==[34,len(src["features"]),34,False,"山东",True,"Shandong",True,False], val
    assert not errors,errors
    status=0
    print("Qt geographic integration: 34 clickable regions, all source features, click/filter/highlight/zoom/locale passed.")
    if len(sys.argv)>2:
        def shot():
            assert view.grab().save(sys.argv[2])
            app.quit()
        QTimer.singleShot(700,shot)
    else: app.quit()
def loaded(ok):
    assert ok
    js="""(function(){
 const m=installGeography(SOURCE,"DataV / AMap · 2021.5");
 const a=[m.provinceCount,m.features.length,document.querySelectorAll("[data-province]").length,document.getElementById("geoCanvas").hidden];
 document.querySelector('[data-province="山东"]').dispatchEvent(new MouseEvent("click",{bubbles:true}));
 a.push(document.getElementById("province").textContent);
 document.getElementById("geoFocus").click();a.push(GEO.view[2]<GEO.bounds[2]);document.getElementById("geoReset").click();
 document.getElementById("lang").click();a.push(document.getElementById("province").textContent);
 document.getElementById("q").value="Jiangsu";document.getElementById("q").dispatchEvent(new Event("input"));a.push(document.querySelector('[data-province="山东"]').getAttribute("data-match")==="false");
 document.getElementById("q").value="";document.getElementById("q").dispatchEvent(new Event("input"));
 document.getElementById("lang").click();document.querySelector('[data-province="山东"]').dispatchEvent(new MouseEvent("click",{bubbles:true}));
 a.push(document.getElementById("grid").hidden===false);return a})()"""
    view.page().runJavaScript("const SOURCE="+json.dumps(src,ensure_ascii=False)+";"+js,check)
view.loadFinished.connect(loaded)
view.show()
view.load(QUrl.fromLocalFile(str(ROOT/"index.html")))
QTimer.singleShot(30000,app.quit)
app.exec_()
sys.exit(status)
