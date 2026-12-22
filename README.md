# 栖学 · 自习座位预约

这是软件过程管理课程项目的 M1 演示，主要做自习室的选座、预约和签到。M2、M3 的审批和工单由组员实现，这里预留了联调接口。

## 怎么运行

需要 Python 3.11 或更新版本。Windows 可以双击 `start.bat` 或 `启动演示.bat`，第一次运行时会联网安装依赖。也可以在项目目录里手动启动。

```sh
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn m1_demo.app:app --host 127.0.0.1 --port 8000
```

启动后打开 <http://127.0.0.1:8000>，接口文档在 `/docs`。前端直接用 HTML、CSS 和 JavaScript，后端用 FastAPI 和 SQLite。第一次启动会自动建好 3 间教室和 72 个座位。

预约记录存在 `m1_demo/demo.sqlite3`。如果想清空演示数据，可以先停服务，再删除这个文件。下次启动会重新生成初始数据。

## 可以试什么

- 选教室、日期和时段，按需筛选带插座的座位。一次最多约 4 小时，座位和个人的预约时间都不能重叠。
- 在「我的预约」里查看记录、取消预约，或用动态码签到。预约开始前 15 分钟会收到提醒，开始后 10 分钟还没签到会再提醒一次，超过 15 分钟会自动取消并记一次违约。
- 从右上角切到管理员，试试调整开放时间、增减可用座位，或查看预约和签到统计。右上角切换的是模拟身份，请只在本地运行演示。

想试完整流程或联调接口，可以看 [M1 演示与接口说明](docs/M1演示与接口.md)。

## 跑测试

```sh
python -m unittest discover -s tests -v
```

提交和 PR 会触发 GitHub Actions。CI 用 Python 3.11 和 3.12 跑单元测试与 API 集成测试，检查依赖是否兼容，并用 Node.js 检查前端脚本语法。每次成功运行都会附上后端覆盖率报告。

在本地查看后端覆盖率，可以运行下面的命令。CI 的覆盖率门槛为 80%，统计范围是 `m1_demo` 的 Python 代码，包含分支覆盖。

```sh
python -m pip install -r requirements-dev.txt
python -m coverage run --branch --source=m1_demo -m unittest discover -s tests -v
python -m coverage report --show-missing --fail-under=80
```

并入总项目时，把 `.github/workflows/m1-ci.yml` 放在目标仓库根目录的 `.github/workflows/` 下。如果 M1 放在子目录，要同步调整工作流里的命令执行目录、依赖缓存路径和报告路径。目标仓库可以把 `M1 Python 3.11`、`M1 Python 3.12` 和 `M1 JavaScript syntax` 设为合并前必须通过的检查。
