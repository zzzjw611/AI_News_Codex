# AI_News_Codex

## 本地预览页面生成效果

你之前报错的根因是：命令在 `~` 目录执行，系统会去找 `~/scripts/preview_brief.py`，所以找不到文件。

### 方式 A（推荐，一条命令）

在任意目录都可以运行：

```bash
/path/to/AI_News_Codex/preview.sh
```

脚本会自动：
1. 生成 `dist/brief.html`
2. 在仓库根目录启动 `http.server`
3. 输出可访问地址

浏览器打开：
- `http://localhost:8000/dist/brief.html`

---

### 方式 B（手动执行）

1. 先进入仓库根目录（非常重要）：

```bash
cd /path/to/AI_News_Codex
```

2. 生成 HTML：

```bash
python3 scripts/preview_brief.py
```

3. 启动本地静态服务：

```bash
python3 -m http.server 8000
```

4. 浏览器打开：

- `http://localhost:8000/dist/brief.html`

---

## 常见问题排查

- 如果报：`can't open file '.../scripts/preview_brief.py'`
  - 说明你不在仓库根目录；先 `cd /path/to/AI_News_Codex`，或者直接用方式 A。

- 如果报：`GET /dist/brief.html 404`
  - 说明 `dist/brief.html` 还没生成，先执行 `python3 scripts/preview_brief.py`。

- 如果端口占用：
  - 改用 `python3 -m http.server 8001`，并访问 `http://localhost:8001/dist/brief.html`。
