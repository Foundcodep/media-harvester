import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path
import yt_dlp

def sanitize_filename(name: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "", name).strip()

def generate_nfo(metadata: dict, output_path: Path):
    root = ET.Element("episodedetails" if metadata.get("is_series") else "movie")
    
    title = ET.SubElement(root, "title")
    title.text = metadata.get("title", "")
    
    plot = ET.SubElement(root, "plot")
    plot.text = metadata.get("description", "")
    
    studio = ET.SubElement(root, "studio")
    studio.text = metadata.get("extractor_key", metadata.get("platform", "Unknown"))
    
    premiered = ET.SubElement(root, "premiered")
    upload_date = metadata.get("upload_date", "")
    if len(upload_date) == 8:
        upload_date = f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:]}"
    premiered.text = upload_date

    tree = ET.ElementTree(root)
    tree.write(output_path, encoding="utf-8", xml_declaration=True)

class HarvesterDownloader:
    def __init__(self, output_base: str = "./downloads"):
        self.output_base = Path(output_base)
        self.output_base.mkdir(parents=True, exist_ok=True)

    def download(self, url: str) -> dict:
        ydl_opts_meta = {
            "quiet": True,
            "skip_download": True,
            "extract_flat": False,
        }

        with yt_dlp.YoutubeDL(ydl_opts_meta) as ydl:
            info = ydl.extract_info(url, download=False)

        platform = sanitize_filename(info.get("extractor_key", "Unknown"))
        uploader = sanitize_filename(info.get("uploader", info.get("channel", "Anonymous")))
        title = sanitize_filename(info.get("title", "Untitled"))
        upload_date = info.get("upload_date", "nodate")

        target_dir = self.output_base / platform / uploader
        target_dir.mkdir(parents=True, exist_ok=True)

        base_name = f"{upload_date}_{title}"
        out_template = str(target_dir / f"{base_name}.%(ext)s")

        ydl_opts = {
            "outtmpl": out_template,
            "format": "bestvideo+bestaudio/best",
            "writethumbnail": True,
            "merge_output_format": "mp4",
            "quiet": False,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # 生成 NFO 元数据
        nfo_path = target_dir / f"{base_name}.nfo"
        generate_nfo(info, nfo_path)

        return {
            "platform": platform,
            "uploader": uploader,
            "title": title,
            "output_dir": str(target_dir),
            "status": "success"
        }
