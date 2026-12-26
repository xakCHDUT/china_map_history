# 中国历史地理图鉴 · China Historical Atlas

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

从今日地理位置出发，理解中国省级行政区简称的由来与历史建置。一个面向公众学习的中英双语交互式历史地名图鉴。

**[在线体验 / Open the Atlas](https://xakchdut.github.io/china_map_history/)** · [版本历史 / Releases](https://github.com/xakCHDUT/china_map_history/releases) · [问题与建议 / Issues](https://github.com/xakCHDUT/china_map_history/issues)

## 功能 / Features

- 34 个省级行政区，中英文简称解释与 34 篇地名辨析。
- 69 条历史线索按时代分类，关联省份及 35 个参考来源。
- 现行地理图层、点击高亮、搜索筛选、缩放、局部定位、响应式移动布局。
- 记录可导出 Word、PDF（浏览器打印）及 JSON，无账号或服务器依赖。
- 地理数据不可用时，仍可使用明确标注的区域位置示意、搜索、地名故事与时代索引。

This bilingual educational atlas explores the origins of provincial abbreviations and historical place names. It visualizes present-day geography and indexes historical events; it does **not** reconstruct historical territorial boundaries.

## 本地使用 / Getting started

网页主体无需安装任何依赖。下载或克隆本仓库，打开根目录的 `index.html` 即可离线浏览文字资料、示意图和时代索引。若希望自动请求在线地理图层，可通过静态 HTTP 服务打开网页：

```bash
git clone https://github.com/xakCHDUT/china_map_history.git
cd china_map_history
python -m http.server 8000
```

访问 http://localhost:8000/ 。也可在页面本地导入合法获得的 GeoJSON；不需要将文件上传至服务器。可选 Python/Qt 桌面版使用 `python -m pip install -r requirements.txt` 后运行 `python main.py`（依赖许可证见下文）。

## 项目结构 / Development

| 路径 | 用途 |
|---|---|
| `data/provinces.json` | 双语地名与历史线索、来源 |
| `web/template.html` | 网页结构与交互 |
| `web/geo.js` | 地理图层解析与显示 |
| `build.py` | 生成独立的 `index.html` |
| `tests/` | 数据、构建、几何与交互验证 |
| `src/` | 可选桌面入口 |

修改源文件后运行：

```bash
python build.py
python -m unittest discover -s tests -p 'test_*.py' -v
# 仅用有权取得的原始省级 GeoJSON，文件不纳入仓库：
node tests/test_geo.cjs /path/to/data.json
# 可选 Qt 环境：桌面和 390px 手机宽度集成验证
python tests/qt_atlas.py /path/to/data.json
```

早期交互测试为旧版历史测试，2.0 的当前验收入口见上方。详见 [2.0 版本说明](V2_RELEASE.md)。

## 贡献 / Contributing

欢迎提交 Issue 和 Pull Request，尤其是具备可验证出处的地名史料纠错、翻译改善、可访问性与测试。请阅读 [贡献指南](CONTRIBUTING.md)。原始 `master` 和 `completion-v1` 分支保留供历史参考。

## 许可证与数据来源 / Licensing

本项目原创源码与自编写文档使用 [MIT License](LICENSE)。地图几何由 [DataV / 高德 GeoAtlas](https://help.aliyun.com/zh/datav/datav-7-0/user-guide/datav-geoatlas-widgets/) 在运行时加载（2021.5，限学习交流），原始几何文件不随仓库或版本包分发。第三方地理数据、来源出版物及可选依赖不属于 MIT 授权，详见 [第三方声明](THIRD_PARTY_NOTICES.md)。

地图仅用于学习交流，不作为测绘、正式出版、导航或历史疆域复原成果，不宣称独立审图号。正式地图应用需另行核查数据授权、审图及相关规范。

The MIT license applies to original project code and documentation, not independently licensed third-party geographic data or reference material. The online geographic layer is a learning resource; the underlying data are not redistributed in this release.
