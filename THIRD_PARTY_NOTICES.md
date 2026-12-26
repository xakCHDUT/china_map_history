# Third-party data and dependencies / 第三方声明

## Geography / 地理数据

- Source: DataV GeoAtlas / AMap (高德开放平台), May 2021. Original endpoint: https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json .
- The provider's [official terms note](https://help.aliyun.com/zh/datav/datav-7-0/user-guide/datav-geoatlas-widgets/) specifies learning and exchange use. The MIT license for original project code does not grant permission to redistribute, sublicense or commercially use the external geometry.
- The original geometry is not committed or packaged; the website requests it from the provider at runtime. The display is present-day geography, not historical boundaries; no independent map approval number is claimed. For official or commercial map use, obtain the appropriate data rights and comply with applicable map requirements.
- Imported local GeoJSON and images remain on the user's device, and are not redistributed by the project. Users must have rights to use their imports.

## Historical references / 历史资料

Historical facts and original editorial notes are presented with citation links in `data/provinces.json`. The linked publications themselves are not licensed or redistributed by the project. Corrections and additional material must be written independently or have appropriate permission.

## Optional desktop dependencies / 可选桌面依赖

The browser application uses native HTML, CSS and JavaScript; it requires no external package installation. The optional desktop edition uses PyQt5 and PyQtWebEngine under their respective upstream terms (GNU GPL v3 or commercial license). See [PyQt](https://riverbankcomputing.com/software/pyqt) and [PyQt-WebEngine](https://www.riverbankcomputing.com/software/pyqtwebengine/intro). No Qt/PyQt binaries are bundled. Distribution of a desktop build with these libraries must comply with their separate license obligations.
