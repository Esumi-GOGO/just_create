# just_create

一个简洁、现代的 Python 项目模板：`src` 布局、`pyproject.toml` 统一配置、开箱即用的 CLI、日志、环境变量配置与测试。

## 目录结构

```text
just_create/
├── pyproject.toml          # 项目元数据、依赖、CLI 入口及 pytest / ruff / mypy 配置
├── .gitignore
├── .env.example            # 环境变量示例（复制为 .env 使用）
├── README.md
├── src/
│   └── just_create/
│       ├── __init__.py     # 版本号 __version__
│       ├── __main__.py     # 支持 python -m just_create
│       ├── cli.py          # 命令行入口（argparse）
│       ├── config.py       # Settings：从环境变量读取配置
│       ├── core.py         # 业务逻辑（与 CLI / IO 解耦）
│       └── log.py          # 日志配置
└── tests/
    ├── conftest.py
    ├── test_cli.py
    ├── test_config.py
    └── test_core.py
```

## 快速开始

要求 Python >= 3.10（当前环境为 3.13）。

```bash
# 1. 创建并激活虚拟环境（Windows PowerShell）
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS / Linux
# source .venv/bin/activate

# 2. 安装项目及开发依赖（可编辑模式）
python -m pip install -e ".[dev]"

# 3. 运行
just-create              # Hello, world!
just-create Ada -g Hi    # Hi, Ada!
python -m just_create --version

# 4. 运行测试与检查
pytest
ruff check .
ruff format --check .
mypy
```

> 尚未 `pip install -e .` 时，`pytest` 也能通过 `pyproject.toml` 中的 `pythonpath = ["src"]` 直接运行；手动运行源码可用 `PYTHONPATH=src python -m just_create`。

## 环境变量

复制 `.env.example` 为 `.env`，并将其中的变量导出到进程环境（本模板不依赖 `python-dotenv`，保持零运行时依赖）：

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `JUST_CREATE_APP_NAME` | `just_create` | 应用名 |
| `JUST_CREATE_GREETING` | `Hello` | 问候语（可被 `-g/--greeting` 覆盖） |
| `JUST_CREATE_DEBUG` | `false` | 开启调试日志（`1/true/yes/on` 为真） |

## 二次开发：替换成你自己的项目

1. 全局搜索替换 `just_create` → 你的包名（同时改 `src/just_create` 目录名）。
2. 修改 `pyproject.toml` 中的 `name`、`description`、`[project.scripts]` 入口点。
3. 同步 `src/<包名>/__init__.py` 与 `pyproject.toml` 里的版本号。
4. 在 `core.py` 写业务逻辑、`cli.py` 写命令、`config.py` 加配置项，并补充对应测试。
