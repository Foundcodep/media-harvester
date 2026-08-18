import argparse
import sys
from core.downloader import HarvesterDownloader

def main():
    parser = argparse.ArgumentParser(description="Media Harvester - 全平台媒体自动化抓取与归档")
    parser.add_argument("url", help="目标媒体链接 (支持 B站, YouTube, 抖音等)")
    parser.add_argument("-o", "--output", default="./downloads", help="NAS 输出根目录 (默认: ./downloads)")
    
    args = parser.parse_args()
    
    print(f"🚀 开始抓取: {args.url}")
    downloader = HarvesterDownloader(output_base=args.output)
    try:
        res = downloader.download(args.url)
        print(f"✅ 下载完成！")
        print(f"📁 归档路径: {res['output_dir']}")
        print(f"🎬 标题: {res['title']}")
    except Exception as e:
        print(f"❌ 下载失败: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
