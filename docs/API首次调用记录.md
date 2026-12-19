# 大模型 API 首次调用记录

- 日期：2026-12-20
- 接口：`https://api.deepseek.com/chat/completions`
- 模型：`deepseek-chat`
- 脚本：`src/test_api.py`

## 运行结果

```
status: 200
content: 我是DeepSeek，由深度求索公司创造的AI助手，能帮你解答问题、处理文档、联网搜索，还能接收你上传的图片并分析其中的可见信息，支持超长上下文和文件上传，完全免费使用。
usage: {'prompt_tokens': 8, 'completion_tokens': 49, 'total_tokens': 57, 'prompt_tokens_details': {'cached_tokens': 0}, 'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 8}
```

`status: 200` 表示调用成功；`total_tokens: 57` 为本次调用的 Token 消耗。
（回复中“完全免费使用”是模型的自述，实际计费以 DeepSeek 平台为准。）
