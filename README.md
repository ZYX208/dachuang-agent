\# 面向中小商家的自媒体小账号运营与拟人度评估智能体





\## 项目目标



本项目拟设计并实现一套面向中小商家的小账号运营与拟人度评估智能体系统：为商家提供的每个小账号建立人设档案，自动生成并发布日常内容；把商家需求解析为检索意图，在平台内搜索并匹配目标帖子，结合视频内容生成拟人化回复；由买家智能体对生成的帖子与回复进行拟人度评估，输出判定、置信度与证据链，并把结论回写生成环节。发布采用“自动发送 + 人工确认”双模式，默认由商家在智能体页面确认后发送，低风险内容可开启自动发送，以保证过程可控。



\## 技术栈



| 类别 | 选型 |

| --- | --- |

| 语言 | Python 3.11 |

| HTTP 请求 | requests |

| 密钥管理 | python-dotenv |

| 模型 API | DeepSeek/Gemini/ChatGPT6.3Astra，兼容 OpenAI 接口 |

| 版本管理 | Git + GitHub |



\## 快速开始



\### 1. 环境要求

\- Python 3.10+

\- Git



\### 2. 安装



```bash

\\# 克隆仓库

git clone https://github.com/ZYX208/dachuang-agent.git

cd dachuang-agent



\\# 创建并激活虚拟环境

python -m venv .venv

.\\\\.venv\\\\Scripts\\\\Activate.ps1   # PowerShell

\\# source .venv/Scripts/activate  # Git Bash 用这行



\\# 安装依赖

pip install -r requirements.txt

```



\### 3. 配置密钥



把 `.env.example` 复制成 `.env`，填入你自己的 API key：



```

API\\\_KEY=sk-你的真实密钥

```



> `.env` 已被 `.gitignore` 挡住，不会上传。每人用自己的 key，费用各算各的。



\### 4. 运行



```bash

python src/main.py

```



\## 项目结构



```

dachuang-agent/

├── README.md            # 本文件

├── .gitignore           # 拦住 .env / .venv 等

├── requirements.txt     # 依赖清单

├── .env.example         # 密钥模板（空值，可提交）

├── src/

│   ├── main.py          # 入口

│   ├── agent.py         # 智能体核心逻辑

│   ├── tools/           # 工具函数

│   └── prompts/         # 提示词

├── tests/               # 测试

└── docs/                # 需求文档等

```



\## 分工



| 成员 | 角色 | 主责范围 | 协同配合 |

| --- | --- | --- | --- |

| 郑雨欣 | 项目负责人 / 数据分析与商业运营 | 进度统筹与门禁验收；商户调研与试点签约；合规词表与授权边界；业务指标口径；盲评实验与统计归因；结题报告主笔 | 相关性金标集、内容日历排期、双盲交叉标注 |

| 茶春华 | AI 与算法负责人 | 统一大模型调用层；人设图文生成与三维打分；需求解析与四维匹配；视频多源焦点提取与回复生成；买家智能体双通道评估与证据链回写 | 敏感词正则、提示词版本管理、消融与对抗实验 |

| 常康宁 | 前端与软件开发 / 评测流水线 | FastAPI Web 视图与表单校验；Jinja2 + HTMX 交互界面；pandas + plotly 看板与周期报告导出；一键评测流水线与自动化测试 | 证据链原文切片高亮、内部盲标工具、演示视频 |

| 谭莘怡 | 产品与需求设计负责人 | 业务泳道与数据流建模；PRD 需求规格；结构化数据字典；发布与异常处理状态机；高保真原型；五级拟人度标注规范；测试用例 | 边界样本裁定、商家上手指南、答辩 PPT |

| 张力天 | 数据库与后端 / 浏览器自动化 | FastAPI 核心业务服务；PostgreSQL 表结构与迁移；Redis 缓存/幂等锁/异步任务；Playwright 自动化引擎（会话隔离、三级定位、异常熔断）；Docker 部署 | 大模型哈希缓存与预算熔断、trace\_id 审计、故障注入演练 |





\## 开发规范



\- 不直接往 `main` 推代码，一律开分支 → PR → 组长 review 合并

\- 提交信息写清楚：`feat:` 新功能 / `fix:` 修 bug / `docs:` 文档

\- 新装了包记得 `pip freeze > requirements.txt` 更新清单

