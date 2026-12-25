"""Exercise the desktop bridge and live endpoint. Requires internet and Qt."""
from pathlib import Path
import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QUrl,QTimer
from PyQt5.QtWebEngineWidgets import QWebEnginePage
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.geo_loader import install_bridge
app=QApplication([])
page=QWebEnginePage()
bridge=install_bridge(page)
status=1
polls=0
def checked(res):
    global status,polls
    if res and res[0]==34 and res[1]==35:
        status=0
        print("Live DataV through Qt native bridge:",res,flush=True)
        app.quit()
    elif res and "未成功" in res[2]:
        print("Online failure:",res,flush=True)
        app.quit()
    else:
        polls+=1
        if polls<25:QTimer.singleShot(1000,check)
        else:print("Timeout:",res);app.quit()
def check():
    page.runJavaScript("[GEO.model?.provinceCount||0,GEO.model?.features.length||0,$('geoStatus').textContent]",checked)
def load(ok):
    assert ok
    def click():
        page.runJavaScript("document.getElementById('loadGeo').click()")
        QTimer.singleShot(1000,check)
    QTimer.singleShot(500,click)
page.loadFinished.connect(load)
page.load(QUrl.fromLocalFile(str(ROOT/"index.html")))
QTimer.singleShot(30000,app.quit)
app.exec_()
if bridge.worker and bridge.worker.isRunning():bridge.worker.wait(16000)
sys.exit(status)
