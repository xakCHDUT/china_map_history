# 中国历史地理图鉴 · China Historical Atlas

从今日地理位置出发，理解中国省级行政区简称的由来与历史建置。

## 在线入口
本分支为 2.0 独立网页，根目录 index.html 可直接作为 GitHub Pages 静态入口。无需登录、Python 或其他安装。

## 图鉴内容
- 34 个省级行政区；中英文简称解释及34篇地名辨析；
- 69 条历史线索按时代分类，关联省份及35个参考来源；
- 真实地理图层、省级点击高亮、筛选、缩放、局部定位，手机适配；
- 记录导出至 Word、PDF（浏览器打印）、JSON；
- 旧版 Python 桌面入口仍可选择使用。

## 数据用途
[DataV / 高德 GeoAtlas](https://help.aliyun.com/zh/datav/datav-7-0/user-guide/datav-geoatlas-widgets/) 公开教育数据运行时加载（2021.5，仅供学习交流）；不在仓库分发其几何文件，不宣称独立审图号。地图不是精确测绘、正式出版或历史疆域复原成果。符合许可条件的官方省级 GeoJSON 可以本地导入，标准地图原图也可独立查看。正式发布地图须核查数据许可、审图及相关规范。

## 开发与验证
修改 data/provinces.json、web/template.html 或 web/geo.js 后运行 python build.py。运行 python -m unittest discover -s tests -p test_atlas.py -v。使用自行从公开源获取的原始 GeoJSON 运行 node tests/test_geo.cjs /path/to/data.json；安装 Qt 后可运行 python tests/qt_atlas.py /path/to/data.json 检验真实渲染桌面及手机宽度。详见 V2_RELEASE.md。

原版 master、completion-v1 分支保留。
