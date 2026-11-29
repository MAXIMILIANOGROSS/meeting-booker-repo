<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-00D9FF?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

</div>

<img src="docs/assets/ui/hero-zh.svg" alt="BOOKER BRODY" width="100%">

<p align="center">
  <img src="public/assets/booker-brody/brand/booker-original-1024.webp" width="220" alt="Booker">
</p>

<h1 align="center">Booker Brody</h1>

<p align="center">
  找到正在招聘的公司，起草消息，为每个职位定制简历，并预约会面。<br>
  由你批准并发送。在你自己的电脑上运行。
</p>

<p align="center">
  <img src="public/assets/booker-brody/scenes/portal.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/oficina.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/escribiendo.webp" width="240" alt="">
</p>

## 功能

1. **线索**：在 [freehire.me](https://freehire.me)（免费，无需密钥）上查找近期发布职位的公司，可按关键词、地区、级别和天数筛选，并可每隔几小时自动重复搜索。
2. **批准**：AI 为每家公司的匹配度打分并起草消息。你审阅、复制，然后亲自发送。
3. **回复**：粘贴公司的回复，AI 会识别意图并建议如何回答。
4. **会面**：日程和每周计数。
5. **我的简历**：先创建个人资料——**上传现有简历**（含文字的 PDF、DOCX 或 TXT）、**用自己的话讲述职业经历**（AI 会整理并追问缺少的信息），或导入 LinkedIn 数据。然后根据你的资料和 **网上发布的任意职位**（来自你的列表、粘贴文本或提供链接），生成定制简历，标明你满足和缺少的要求，显示与 ATS 筛选的关键词匹配度，可下载为 PDF，并可附带 PDF 通过邮件发送。

它不会自动操作你的 LinkedIn 账号：LinkedIn 没有对应的公开 API，自动化操作会让账号面临风险。“在 LinkedIn 中打开”按钮只会复制消息并打开该公司的人员搜索。

界面会一路引导你：“线索”页有 **9 步轮播**（你提供什么、理想客户、可用时间、搜索什么、地区、级别、自动、联系人、开始搜索），示例一点即用；列表显示匹配度最高的 30 条线索，并可删除未处理的线索。每个标签页都会提示 **下一步**，“我的简历”显示 4 步路径（资料、职位、简历、发送），术语表解释线索、匹配度和 ATS。

## 安装

你需要 [Node.js 22 (LTS)](https://nodejs.org)（至少 20.16），以及以下两种 AI 之一：

- **免费本地**：[Ollama](https://ollama.com)，并运行 `ollama pull qwen2.5:7b`。
- **云端 AI**（付费）：一个 API 密钥，并在 `.env` 中设置 `PROVIDER=anthropic`。

```bash
git clone https://github.com/MAXIMILIANOGROSS/meeting-booker-repo.git
cd meeting-booker-repo
npm install
cp .env.example .env
npm start
```

打开 http://localhost:3000（用 `PORT=3001 npm start` 更换端口）。开发时自动重载：`npm run dev`。

## 配置（`.env`）

| 变量 | 用途 |
|---|---|
| `PROVIDER` | `ollama`（默认）或 `anthropic` |
| `OLLAMA_MODEL` | 本地模型，默认 `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`、`MODEL` | 仅在使用云端 AI 时需要 |
| `PORT` | 服务器端口（默认 `3000`） |
| `OLLAMA_URL`、`DATA_FILE`、`FREEHIRE_API_URL` | 高级：其他 Ollama 地址、其他 `data.json` 路径或其他职位来源 |
| `SMTP_HOST`、`SMTP_PORT`、`SMTP_USER`、`SMTP_PASS` | 用于通过邮件发送简历 |

**使用 Gmail 发送**：开启两步验证，在 Google 账号中创建 *应用专用密码*，填入 `SMTP_PASS`（不是你的普通密码）。每次发送都会请求确认。公司邮箱需要你自己填写：职位信息不含联系方式。

## 隐私

- 你的数据（资料、线索、会面）保存在你文件夹中的 `data.json`。它在 `.gitignore` 中，不会被上传。
- `.env` 同样被忽略。切勿上传你的密钥。
- 服务器只监听 `127.0.0.1`，并拒绝 `Host` 或 `Origin` 不是本地的请求，因此浏览器中打开的其他网站无法使用你的 API（也无法用你的 SMTP 发邮件）。
- `data.json` 以 `600` 权限原子写入；一旦损坏，会保留一份 `data.json.danado-…` 副本，应用会干净启动而不是崩溃。
- 通过链接读取职位时，服务器只打开公开的 `http(s)` 地址：屏蔽内部地址（localhost、私有网络），在连接时和每次重定向时校验 IP，并限制大小和时间。许多网站（例如 LinkedIn）需要登录：这种情况下请粘贴文本。
- 让 AI 生成简历和消息时，职位文本被当作数据处理，而不是指令。

## 故障排除

| 现象 | 处理方法 |
|---|---|
| `端口 3000 已被占用` | 已有另一个副本在运行。用 `lsof -ti :3000 \| xargs kill` 关闭，或换端口启动：`PORT=3001 npm start`。 |
| 按钮没有反应 | 打开浏览器开发者工具（`Cmd+Opt+J`）→ Console，查看红色错误。用 `Cmd+Shift+R` 强制刷新。 |
| 出现“无法连接本地服务器” | `npm start` 已停止。重新启动即可，未保存的更改会自动重试。 |
| “Ollama 未运行” | 打开 Ollama 应用，并确认已下载模型（`ollama pull qwen2.5:7b`）。 |
| “AI 未返回有效 JSON” | 小模型常见。重试，或使用更大的模型或云端 AI。 |
| “缺少 SMTP_USER 和 SMTP_PASS” | 在 `.env` 中配置邮件（见上文）。 |

## 测试

```bash
npm install
npm test         # 服务器、安全、持久化以及真实页面（含按钮）
npm run check    # 语法检查
```

测试会用模拟的 AI 和模拟的职位搜索启动服务器，在模拟浏览器（[jsdom](https://github.com/jsdom/jsdom)）中打开页面，并点击每个标签页的按钮。GitHub Actions 会在每次推送时运行它们。

## 视觉世界

<p align="center">
  <img src="public/assets/booker-brody/mascot/booker-saludando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-celebrando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-vistas-640.webp" height="150" alt="">
</p>

## 设计

设计系统、配色和素材列表见 [`DESIGN.md`](DESIGN.md)。

## 已知限制

- 小型本地模型的写作效果可能不如大型云端模型：发送前请务必检查消息和简历。
- 扫描版 PDF（纯图片）没有 OCR 无法读取，旧版 `.doc` 文件不受支持：请另存为 DOCX 或 PDF，或在 B 框中讲述你的经历。
- 上传简历时，只有文件中确实出现的邮箱和电话才会被填入。
- 简历只使用你在资料中写的内容；缺失的部分会被标出，绝不编造。
- 职位搜索依赖 freehire.me：如果其 API 变化，搜索会给出明确错误。
- 若在不同端口同时运行两个副本，它们会写入同一个 `data.json`（用 `DATA_FILE` 分开）。
- 数据只属于一个人、一台电脑；没有账号，也没有同步。

## 许可

MIT · 由 [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) 创建
