# 四项公共工程技能学习记录

## 1\. 命令行与虚拟环境

* 常用命令：cd \~ / mkdir dachuang-agent / cd dachuang-agent / pwd / dir
* 虚拟环境：python -m venv .venv，PowerShell 用 .\\.venv\\Scripts\\Activate.ps1 激活
* 踩坑：激活脚本被 PowerShell 执行策略拦截，用 Set-ExecutionPolicy -Scope CurrentUser RemoteSigned 解决
* Traceback 读法：从最后一行错误类型往上找，定位到第一个自己文件的行号

## 2\. Git 最小协作闭环

* 初始化：git init → git remote add origin → git add . → git commit → git push -u origin main
* 分支：git checkout -b feature/week1-learning开任务分支；分支是临时工位，PR 合并后可删
* 踩坑：首次 commit 报 Author identity unknown，用 git config --global user.name/user.email 配身份解决
* .gitignore 挡住 .env 和 .venv；误暂存用 git rm --cached .env 踢出

## 3\. HTTP 与 JSON

* 用 requests.get() 请求公开测试 API：https://jsonplaceholder.typicode.com/todos/1
* 状态码：200 成功；4xx 请求有问题；5xx 服务端问题
* resp.json() 把返回的 JSON 转成 Python 字典
* 实测输出：状态码 200，返回 {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
* 踩坑：代理残留导致 SSL 报错，清掉 HTTP\_PROXY/HTTPS\_PROXY 环境变量后解决

## 4\. Markdown 技术写作

* 用标题、表格、代码块、任务列表写 README，GitHub 自动渲染成网页
* README 写四块：项目目标 / 技术栈 / 怎么跑起来 / 分工表

