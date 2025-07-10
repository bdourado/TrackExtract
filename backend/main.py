from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
import subprocess
import os
import uuid
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import shutil

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DownloadRequest(BaseModel):
    url: HttpUrl

@app.post("/download")
def download_audio(req: DownloadRequest):
    # Create downloads folder if it doesn't exist
    downloads_dir = "downloads"
    os.makedirs(downloads_dir, exist_ok=True)
    
    try:
        subprocess.run(
            ["python3", "videoToMp3.py", str(req.url), downloads_dir],
            check=True,
            cwd=os.path.dirname(os.path.abspath(__file__)),
        )
        
        # Look for folder with video name
        subdirs = [d for d in os.listdir(downloads_dir) if os.path.isdir(os.path.join(downloads_dir, d))]
        if not subdirs:
            raise HTTPException(status_code=500, detail="No video folder found after download.")
        
        video_folder = subdirs[0]
        video_folder_path = os.path.join(downloads_dir, video_folder)
        all_files = os.listdir(video_folder_path)
        print(f"All files in {video_folder_path}: {all_files}")
        
        # Filter only MP3 files that are chapters (start with number)
        files = []
        for f in all_files:
            if f.endswith(".mp3"):
                # Check if file starts with number (is a chapter)
                if f[0].isdigit():
                    files.append(f)
        
        if not files:
            raise HTTPException(status_code=500, detail="No chapter MP3 files found after download.")
        
        return JSONResponse({
            "video_folder": video_folder,
            "files": files
        })
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f"Download failed: {e}")

@app.get("/downloaded/{video_folder}/{filename}")
def get_file_from_video_folder(video_folder: str, filename: str):
    file_path = os.path.join("downloads", video_folder, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, media_type="audio/mpeg", filename=filename) 