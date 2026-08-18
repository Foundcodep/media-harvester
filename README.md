# Media Harvester (媒体收割者)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python Version" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg?style=flat-square" alt="License" />
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
</p>

专为 NAS / 个人私有云打造的全平台无水印媒体抓取与自动化归档工具。

支持将 Bilibili、YouTube、抖音、小红书 等平台的视频和图文一键无水印下载，自动清洗标题、提取元数据，并按照统一的结构化规则归档到 NAS 媒体目录。

---

## ✨ 核心特性

- 🚀 **全平台支持**：内置 `yt-dlp` 与轻量解析引擎，支持 B站、YouTube、抖音、小红书等主流平台。
- 📦 **无水印下载**：自动提取最高画质视频流及无水印图文原图。
- 📁 **自动化归档**：按 `[平台]/[作者]/[发布日期]_[标题]` 结构规范命名并存储。
- 🏷️ **NFO 元数据生成**：自动生成 Jellyfin / Emby / Plex 刮削所需的 `.nfo` 元数据文件。
- 🌐 **双运行模式**：
  - **CLI 命令行**：单链接 / 批量链接快速下载。
  - **Webhook / HTTP API**：供 iOS 快捷指令、浏览器插件、微信/飞书/TG Bot 远程调用。
- 🐳 **Docker 开箱即用**：提供 Dockerfile 与 Compose，一分钟拉起服务。

---

## 📂 归档目录结构

```text
/downloads/
└── bilibili/
    └── 罗翔说刑法/
        ├── 2026-05-20_依法惩处网络暴力的法律思考.mp4
        ├── 2026-05-20_依法惩处网络暴力的法律思考.jpg
        └── 2026-05-20_依法惩处网络暴力的法律思考.nfo
```

---

## 🚀 快速上手

### 方式一：Docker Compose 部署（推荐）

1. 创建 `docker-compose.yml`：

```yaml
version: '3.8'

services:
  media-harvester:
    image: python:3.11-slim
    container_name: media-harvester
    restart: unless-stopped
    working_dir: /app
    volumes:
      - ./:/app
      - /path/to/your/nas/downloads:/downloads
    ports:
      - "8080:8080"
    environment:
      - DOWNLOAD_DIR=/downloads
      - TZ=Asia/Shanghai
    command: >
      bash -c "pip install --no-cache-dir -r requirements.txt &&
               python server.py"
```

2. 启动容器：

```bash
docker compose up -d
```

---

### 方式二：本地运行

#### 1. 安装依赖

```bash
git clone https://github.com/your-username/media-harvester.git
cd media-harvester
pip install -r requirements.txt
```

#### 2. 命令行下载

```bash
# 下载单个链接
python main.py "https://www.bilibili.com/video/BV1xx411c7mD"

# 指定输出目录
python main.py "https://www.youtube.com/watch?v=xxxx" -o /path/to/media
```

#### 3. 启动 API 服务

```bash
python server.py
# 服务将运行在 http://0.0.0.0:8080
```

---

## 🔌 API 接口文档

### `POST /api/download`
提交下载任务。

**Request Body:**
```json
{
  "url": "https://www.bilibili.com/video/BV1xx411c7mD",
  "category": "auto"
}
```

**Response:**
```json
{
  "code": 0,
  "message": "Task created successfully",
  "data": {
    "title": "依法惩处网络暴力的法律思考",
    "author": "罗翔说刑法",
    "status": "completed"
  }
}
```

---

## 🛠️ 配置文件说明 (`config.yaml`)

```yaml
storage:
  download_dir: "./downloads"
  format_template: "{platform}/{uploader}/{upload_date}_{title}"

download:
  max_resolution: "1080p"
  save_thumbnail: true
  generate_nfo: true

server:
  host: "0.0.0.0"
  port: 8080
```

---

## 🤝 参与贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交修改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 新建 Pull Request

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。
