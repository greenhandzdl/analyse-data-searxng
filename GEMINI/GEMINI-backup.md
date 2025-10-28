我需要你完成一个python脚本（python项目依赖用uv管理，注意模块化）用于处理数据。
* 读取`.env`配置：
```toml
SEARXNG_HOST= # SearXNG地址
SEARXNG_PORT=8888 # 访问端口
KEY_WORDS="Counter Strike 2 汰换系统"  # 搜索关键词
TIME_RANGE=20251023-20251028 # 时间范围
OUTPUT_DIR=./output #输出地址
OUTPUT_DATA=./output/json # 返回json数据保存
OUTPUT_DB=./output/db # 保存json数据的数据库文件
OUTPUT_PIC=./output/pic # 渲染结果
```
* 通过w的python包，发送请求并拿回数据。
* 存储数据中每条description，然后对description建立一个大表来存储，每个description都对应一个comments(double)。
* 在往数据库存储的时候，注意用python调用模块分析description的情绪（positive1 negative0，中间是一个偏向，0.5是neutral）。
* 对comments在0~0.34,0.34~0.65,0.65~1提取词元生成云图，对占比在这三个区间看分布生成饼图（表名等用英文）