# bili-api-season-fav-diff

B站合集与收藏夹视频导出及差异对比工具，基于 [bilibili-api-python](https://github.com/Nemo2011/bilibili-api)。

## 环境准备

- Python >= 3.12

**依赖**

| 包 | 用途 |
|---|---|
| `bilibili-api-python` (>=17.4.2) | B站 API 调用 |
| `aiohttp` (>=3.14.1) | 异步 HTTP（bilibili-api 底层依赖） |

以下以 uv 为例，也可以使用 pip / poetry 等工具：

```bash
# macOS / Linux — 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell) — 安装 uv
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# 创建虚拟环境并安装依赖
uv sync

# 或使用 pip
pip install bilibili-api-python aiohttp
```

## 配置

```bash
# macOS / Linux
cp config.example.json config.json

# Windows (PowerShell)
Copy-Item config.example.json config.json

# Windows (CMD)
copy config.example.json config.json
```

编辑 `config.json`，填入你的 B站凭证和目标 ID：

| 字段 | 说明 | 获取方式 |
|---|---|---|
| `sessdata` | B站登录凭证 | 浏览器登录 B站后，从 Cookie 中复制 `SESSDATA` 字段 |
| `uid` | 用户 UID | B站个人空间 URL 中的数字，如 `space.bilibili.com/1473904` |
| `media_id` | 收藏夹 ID | 收藏夹 URL 中的数字，如 `fav.bilibili.com/3771461504` |
| `season_id` | 合集/列表 ID | 合集页面 URL 中的数字，如 `space.bilibili.com/xxx/lists/6449067` |

## 脚本说明

### `season.py` — 导出合集视频

根据 `config.json` 中配置的 `season_id`，下载指定合集中的全部视频信息。

```bash
# uv
uv run python season.py

# pip
python season.py
```

输出 `videos.csv`：

| 序号 | BV号 | 标题 |
|---|---|---|

### `fav.py` — 导出收藏夹视频

根据 `config.json` 中配置的 `uid` 和 `media_id`，下载收藏夹中的全部视频信息。若 `media_id` 为 `null` 则导出该用户的所有收藏夹。

```bash
# uv
uv run python fav.py

# pip
python fav.py
```

输出 `fav_{media_id}_{收藏夹名}.csv`（每个收藏夹一个文件）：

| 序号 | BV号 | 标题 |
|---|---|---|

### `diff.py` — 对比两个视频列表

对比两个 CSV 文件的差异，输出三份文件。

```bash
# uv
uv run python diff.py <CSV文件A> <CSV文件B>

# pip
python diff.py <CSV文件A> <CSV文件B>
```

输出：

| 文件 | 内容 |
|---|---|
| `diff_only_in_videos.csv` | 仅在文件 A 中的视频 |
| `diff_only_in_fav.csv` | 仅在文件 B 中的视频 |
| `diff_common.csv` | 两方共有的视频 |

输出 CSV 格式：

| BV号 | 标题 |
|---|---|
