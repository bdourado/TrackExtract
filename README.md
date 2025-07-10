# Album Maker: YouTube to MP3 Downloader

## Project Structure

- `backend/` — FastAPI server and Python script for downloading/converting YouTube videos to MP3
- `frontend/` — Vue 3 + Vite + TypeScript + Tailwind CSS single-page app

---

## Backend Setup

1. **Install dependencies:**
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Run the server:**
   ```bash
   uvicorn main:app --reload
   ```
   The backend will be available at http://localhost:8000

---

## Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```
2. **Run the dev server:**
   ```bash
   npm run dev
   ```
   The frontend will be available at http://localhost:5173

---

## Usage

1. Paste a YouTube URL in the input field and click Download.
2. If successful, a download link for the MP3 will appear.

---

## Notes
- The backend proxies all `/api` requests.
- Each download is saved in a unique directory.
- The Python script uses `yt-dlp` for downloading and conversion.
- For production, consider adding file cleanup and security improvements. 