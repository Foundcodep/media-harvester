from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import os
from core.downloader import HarvesterDownloader

app = FastAPI(title="Media Harvester API", version="1.0.0")

class DownloadRequest(BaseModel):
    url: str
    output_dir: str = os.getenv("DOWNLOAD_DIR", "./downloads")

@app.post("/api/download")
async def create_download_task(req: DownloadRequest):
    try:
        downloader = HarvesterDownloader(output_base=req.output_dir)
        res = downloader.download(req.url)
        return {"code": 0, "message": "Success", "data": res}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
