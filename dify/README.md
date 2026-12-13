# Dify 工作流

## 文件

- `comment-labeling-v2.ifpkg` —— 评论打标工作流导出包（约 6 KB，本质是 zip）

## 导入方式

Dify → 工作室 → 创建应用 → **导入 DSL / 应用包** → 选择 `comment-labeling-v2.ifpkg`

导入后需要自己在「设置 → 模型供应商」里配置 DeepSeek 的 API Key。**包内不含任何密钥。**

## 工作流结构

```
开始（comments_json / batch_size）
  └→ 规则预过滤（代码）
       去重、丢弃纯表情与超短文本、编号切批
       输出 prompt_block / ids_json / count / texts_json
     └→ LLM 标注（deepseek-v4-flash）
          按固定枚举输出 JSON
        └→ Schema 校验（代码）
             枚举白名单、条数对齐、证据子串核验、置信度归一
             输出 status / labels_json / errors / need_human / need_review
           └→ 条件分支：status == ok ?
                 ├ 是 → 输出A（labels_json / need_human / errors）
                 └ 否 → 修复LLM → 输出B（带错误清单重新标注，交人工复核）
```

## 接口约定

**输入**

| 字段 | 类型 | 说明 |
|---|---|---|
| `comments_json` | 字符串 | 评论数组的 JSON，形如 `[{"comment_id":"c001","text":"..."}]` |
| `batch_size` | 数字 | 单批条数，建议 20（超过 75 条易被 max_tokens 截断） |

**输出**

| 字段 | 类型 | 说明 |
|---|---|---|
| `labels_json` | 字符串 | 标签数组的 JSON，每条含 sentiment / topic / intent / is_ad / confidence / evidence_span |
| `need_human` | 字符串 | `"true"` 表示校验未通过，需人工复核 |
| `errors` | 字符串 | 具体错误清单，形如 `c003.intent='spamx' 非法` |

## 标注口径

| 维度 | 取值 |
|---|---|
| sentiment | positive / neutral / negative / unclear |
| topic | 价格 / 易用 / 外观 / 服务 / 物流 / 质量 / 售后 / 其他 |
| intent | ask_price / ask_usage / complain / praise / chat / spam / other |

## 关键参数

| 参数 | 值 | 原因 |
|---|---|---|
| 模型 | deepseek-v4-flash | 分类任务够用、成本低 |
| 温度 | 0 | 分类要可复现 |
| max_tokens | 16000 | 75 条约需 6500 tokens，留足余量 |
| 思考模式 | 关闭 | 纯标注不需要推理，开了反而拖慢并挤占输出 |
| 待复核阈值 | confidence < 0.75 | 按实际置信度分布校准，0.6 太低会漏 |

## 已知限制

- 3 星（中性）评论的一致率仅约 50%，星级不能作中性档的金标，需人工裁定；
- 同一批数据多次运行结果存在非确定性，评测应取多次众数；
- 本工作流为原型验证用，正式系统按 `src/comment_analysis/` 的 Python 模块实现。
