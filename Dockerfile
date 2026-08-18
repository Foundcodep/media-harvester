FROM python:3.11-slim

# 设置时区与环境变量
ENV TZ=Asia/Shanghai \
    DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    DOWNLOAD_DIR=/downloads

# 安装 ffmpeg 及基础网络工具
RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg ca-certificates && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 复制依赖清单并安装
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制源码
COPY . .

# 暴露 Web API 端口
EXPOSE 8080

# 默认启动 API 服务
CMD ["python", "server.py"]
