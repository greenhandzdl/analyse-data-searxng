请你编写一个 Python 脚本，使用 `uv` 管理项目依赖，并采用模块化设计，用于处理以下数据：

1.  **配置读取**：从 `.env` 文件中读取以下配置信息：

    *   `SEARXNG_HOST`: SearXNG 服务器地址
    *   `SEARXNG_PORT`: SearXNG 服务器端口，默认为 8888
    *   `KEY_WORDS`: 搜索关键词，例如 "Counter Strike 2 汰换系统"
    *   `TIME_RANGE`: 搜索时间范围，格式为 `YYYYMMDD-YYYYMMDD`，例如 "20251023-20251028"
    *   `OUTPUT_DIR`: 输出文件夹路径，例如 "./output"
    *   `OUTPUT_DATA`: JSON 数据保存路径，例如 "./output/json"
    *   `OUTPUT_DB`: 数据库文件保存路径，例如 "./output/db"
    *   `OUTPUT_PIC`: 图片渲染结果保存路径，例如 "./output/pic"
2.  **数据获取**：使用 searxng-wrapper 的 Python 包，根据上述关键词和时间范围向 SearXNG 服务器发送请求，并获取返回的数据。
3.  **数据存储与情绪分析**：

    *   将每条数据的 `description` 字段提取出来。
    *   创建一个名为 `descriptions` 的数据库表，用于存储所有 `description` 数据。
    *   每条 `description` 数据对应一个 `comment` 字段（Double 类型），用于存储该 `description` 的情绪分析结果。
    *   使用 Python 模块调用情感分析模型，分析每条 `description` 的情绪，并将结果存储为 0 到 1 之间的浮点数：0 代表负面，1 代表正面，0.5 代表中性。
4.  **数据可视化**：

    *   将 `comment` 值划分为三个区间：0\~0.34, 0.34\~0.65, 0.65\~1。
    *   分别提取每个区间内的 `description` 的词元（token），生成词云图。
    *   统计每个区间内 `description` 的数量占比，生成饼图。
    *   数据库表名、字段名以及生成的文件名等全部使用英文。