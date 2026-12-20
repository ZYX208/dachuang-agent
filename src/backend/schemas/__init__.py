# -*- coding: utf-8 -*-
"""schemas —— Pydantic 请求 / 响应模型（接口的输入输出契约）。

前端发来的 JSON 用 *Create / *Update 校验；返回前用 *Out 过滤字段、转 dict。
这一层不碰数据库，只描述数据形状。"""
