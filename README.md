# analyse-data-searxng

一个用于分析 SearXNG 数据并进行情感分析和可视化的 Python 项目。

## 功能特点

- 从 SearXNG 服务器获取搜索结果
- 对检索内容进行情感分析
- 生成不同情感范围的词云图
- 创建显示情感分布的饼图
- 支持中文文本处理和可视化
- 可配置的搜索和处理参数

## 环境要求

- Python 3.12+
- `uv` 包管理器

## 安装

1. 克隆仓库：
   ```bash
   git clone <repository-url>
   cd analyse-data-searxng
   ```

2. 使用 uv 安装依赖：
   ```bash
   uv sync
   ```

## 配置

项目使用 `.env` 文件进行配置。复制示例文件并按需修改：

```bash
cp .env.example .env
```

可用的参数包括：

- `SEARXNG_HOST`: SearXNG 服务器地址 (默认: localhost)
- `SEARXNG_PORT`: SearXNG 服务器端口 (默认: 8888)
- `KEY_WORDS`: 搜索关键词
- `TIME_INTERVAL`: 搜索时间间隔 (day, week, month, year) (默认: month)
- `LIMITS`: 获取结果的最大数量 (默认: 300)
- `FONT_DIR`: 中文字体目录 (默认: ./fonts)
- `OUTPUT_DIR`: 输出目录 (默认: ./output)
- `OUTPUT_DATA`: JSON 数据输出目录 (默认: ./output/json)
- `OUTPUT_DB`: 数据库输出目录 (默认: ./output/db)
- `OUTPUT_PIC`: 可视化输出目录 (默认: ./output/pic)

## 使用方法

### 运行脚本

主入口点位于项目根目录：

```bash
python main.py
```

### 使用虚拟环境

要在正确环境中运行：

```bash
source .venv/bin/activate
python main.py
```

或者直接运行：

```bash
cd /path/to/analyse-data-searxng && source .venv/bin/activate && python main.py
```

## 中文字体支持

要在可视化中正确显示中文字符，请在 `FONT_DIR` 目录（默认：./fonts）中放置中文字体文件。支持的字体格式包括：

- TTF (TrueType 字体)
- OTF (OpenType 字体)
- TTC (TrueType 集合字体)

项目会自动使用目录中找到的第一个字体文件进行可视化。

## 输出

项目生成：

1. 包含搜索结果的 JSON 文件，位于 `OUTPUT_DATA` 目录
2. 包含处理后描述的 SQLite 数据库，位于 `OUTPUT_DB` 目录
3. 可视化（词云图、饼图），位于 `OUTPUT_PIC` 目录

## 项目结构

```
analyse-data-searxng/
├── main.py                  # 入口点脚本
├── .env                    # 配置文件
├── pyproject.toml          # 项目依赖
├── README.md              # 本文档
├── src/                   # 源代码模块
│   └── analyse_data_searxng/
│       ├── __init__.py
│       ├── config.py       # 配置加载
│       ├── searxng_client.py # SearXNG 客户端
│       ├── database.py     # 数据库操作
│       ├── sentiment_analysis.py # 情感分析
│       ├── visualization.py # 可视化生成
│       └── main.py         # 主执行逻辑
├── fonts/                 # 字体目录
├── output/                # 输出目录
│   ├── json/              # JSON 输出
│   ├── db/                # 数据库输出
│   └── pic/               # 可视化输出
└── .venv/                 # 虚拟环境
```