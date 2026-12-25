"""Qt bridge for the one authorized education-only public map endpoint.
No account, cookies, tokens, or local data are sent. No raw geometry is saved.
"""
import json
import urllib.request
from PyQt5.QtCore import QFile, QIODevice, QObject, QThread, pyqtSignal, pyqtSlot
from PyQt5.QtWebChannel import QWebChannel

DATAV_URL = "https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json"
MAX_BYTES = 20 * 1024 * 1024

def fetch_geography():
    req = urllib.request.Request(DATAV_URL, headers={"Accept": "application/json", "User-Agent": "ChinaMapHistory-Education/1.1"})
    with urllib.request.urlopen(req, timeout=15) as response:
        if response.geturl() != DATAV_URL:
            raise ValueError("Unexpected map data URL")
        if response.status != 200:
            raise ValueError("Unexpected HTTP status")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Map data exceeds 20 MB")
    raw = data.decode("utf-8")
    parsed = json.loads(raw)
    if parsed.get("type") != "FeatureCollection":
        raise ValueError("Expected GeoJSON FeatureCollection")
    return raw

class FetchThread(QThread):
    done = pyqtSignal(str, str)

    def run(self):
        try:
            self.done.emit(fetch_geography(), "")
        except Exception as exc:
            self.done.emit("", str(exc))

class GeoBridge(QObject):
    result = pyqtSignal(str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.worker = None

    def shutdown(self):
        # Avoid destroying a running worker if the desktop window is closed during fetch.
        if self.worker is not None and self.worker.isRunning():
            self.worker.wait()

    @pyqtSlot()
    def request(self):
        if self.worker is not None and self.worker.isRunning():
            return
        self.worker = FetchThread(self)
        self.worker.done.connect(self.result)
        self.worker.start()

def install_bridge(page):
    """Expose a narrowly scoped remote GET after the local page has loaded."""
    bridge = GeoBridge(page)
    channel = QWebChannel(page)
    channel.registerObject("geoBridge", bridge)
    page.setWebChannel(channel)
    resource = QFile(":/qtwebchannel/qwebchannel.js")
    if not resource.open(QIODevice.ReadOnly):
        return None
    script = bytes(resource.readAll()).decode("utf-8")
    resource.close()
    def on_load(ok):
        if not ok or not page.url().isLocalFile():
            return
        page.runJavaScript(script + """
        new QWebChannel(qt.webChannelTransport, function(channel) {
          const bridge = channel.objects.geoBridge;
          window.nativeGeoFetch = function() {
            return new Promise((resolve,reject) => {
              const receive = (data,error) => {
                bridge.result.disconnect(receive);
                if(error) reject(new Error(error)); else resolve(data);
              };
              bridge.result.connect(receive);
              bridge.request();
            });
          };
        });
        """)
    page.loadFinished.connect(on_load)
    # Keep explicit references for workstation shutdown and tests.
    page._geo_bridge, page._geo_channel = bridge, channel
    return bridge
