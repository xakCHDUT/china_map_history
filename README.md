# 中国历史地图 - 省份简称由来应用

一个展示中国地图和各省份简称由来的桌面应用程序。

## 功能特性

- 🗺️ 交互式中国地图
- 📍 34个省份的详细资料
- 🔍 搜索和筛选功能
- 📜 丰富的历史背景和典故
- 💻 跨平台桌面应用（Windows/Mac/Linux）

## 技术栈

- **GUI框架：** PyQt5
- **地图可视化：** pyecharts
- **数据处理：** pandas
- **数据格式：** JSON

## 安装步骤

### 1. 克隆项目

```bash
git clone <repository-url>
cd china_map_history
```

### 2. 创建虚拟环境

```bash
python -m venv venv
```

### 3. 激活虚拟环境

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. 安装依赖

```bash
pip install -r requirements.txt
```

### 5. 运行应用

```bash
python main.py
```

## 项目结构

```
china_map_history/
├── main.py              # 应用入口
├── requirements.txt      # 依赖列表
├── data/               # 数据文件
│   └── provinces.json  # 省份数据
├── src/                # 源代码
│   ├── __init__.py
│   ├── main_window.py   # 主窗口
│   ├── left_sidebar.py  # 左侧边栏
│   ├── right_panel.py   # 右侧信息面板
│   └── data_manager.py  # 数据管理
├── docs/               # 文档
└── venv/               # 虚拟环境
```

## 使用指南

1. **浏览省份：**
   - 在左侧边栏点击省份列表
   - 或使用搜索框搜索省份名称、简称或历史关键词

2. **查看信息：**
   - 简介标签页：基础信息
   - 简称由来标签页：历史背景
   - 历史典故标签页：相关故事和诗词

3. **筛选功能：**
   - 使用区域下拉菜单按地区筛选
   - 使用搜索框进行关键词搜索

## 数据格式

省份数据存储在 `data/provinces.json` 中，格式如下：

```json
{
  "name": "江苏",
  "abbreviation": "苏",
  "abbreviation_origin": {
    "source": "简称来源说明",
    "period": "历史时期",
    "historical_context": "详细历史背景"
  },
  "related_stories": ["典故1", "典故2"],
  "neighboring_provinces": ["上海", "浙江", "安徽", "山东"],
  "region": "华东地区"
}
```

## 开发计划

- [x] 基础界面搭建
- [x] 数据管理模块
- [x] 搜索和筛选功能
- [ ] 交互式地图集成
- [ ] 历史时间线功能
- [ ] 图片展示功能
- [ ] 导出为 PDF/Word
- [ ] 多语言支持

## 贡献指南

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

## 联系方式

如有问题，请提交 Issue。
