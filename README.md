# TrackExtract

A sleek, full-stack web application that downloads YouTube videos and meticulously extracts them into individual MP3 tracks based on video chapters. Redesigned with a stunning premium dark mode UI and packed with automated Docker instructions.

## 🌟 Key Features

- **🎵 High-Quality Extractions:** Download YouTube videos automatically as high-quality MP3s.
- **📂 Smart Chapter Splitting:** Automagically splits audio into individual labeled tracks based on embedded video chapters.
- **✨ Premium Dark Aesthetics:** Uses Vue 3, Tailwind CSS, and headless principles featuring glassmorphism surfaces and dark-themed visual gradients.
- **⚡ Fast Python Backend:** FastAPI backend powered by `yt-dlp` and `ffmpeg`.
- **🔗 Direct Tracks & Proxy:** One-click downloads with a smart Nginx Docker proxy handling large chunk streams up to 10 minutes easily.

## 🚀 Docker & NAS Deployment (Recommended)

To deploy **TrackExtract** onto a Network Attached Storage (NAS) or any modern server, a completely containerized setup using Docker Compose is fully provided. No local Node.js or Python environments required!

### 1. Requirements
- Docker & Docker Compose installed on your system/NAS.
- Access to terminal/SSH on the target host.

### 2. Steps to Run

Clone the repository and spin it up with Docker:
```bash
git clone <repository-url> trackextract
cd trackextract

# Start the application in detached mode
docker compose up -d
```

### 3. Usage & Connectivity
- The application will be automatically served internally. Simply access `http://<your-server-ip>:8081`.
- Downloaded audio files are persisted natively inside the `downloads` directory situated adjacent to the `docker-compose.yml`.
- We've configured the container to correctly map to standard NAS users securely (`user: 1000:1000`), so downloaded MP3s will NOT encounter permission conflicts!

## 💻 Local Development Setup

If you wish to edit and run the environment natively out of Docker, follow the manual development steps below.

### Prerequisites
- **Python 3.10+**
- **Node.js 18+**
- **ffmpeg** (for audio extraction and clipping)

### Backend (FastAPI + Python)
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Start the local uvicorn server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend (Vue 3 + Vite)
```bash
cd frontend
npm install

# Copy env
cp .env.example .env

# Start dev compiler
npm run dev
```

The frontend will run on `http://localhost:5173`. Make sure the internal `.env` `VITE_API_URL` resolves the active backend port correctly.

## 🛡️ Troubleshooting

- **504 Gateway Timeout Errors?** The Nginx frontend proxy resolves large tracks natively now, but double check network saturation constraints on slower NAS spinning drives.
- **No File Permission?** Docker Compose binds `downloads` to UID/GID 1000. Use `chown -R 1000:1000 downloads` to secure permissions.
- **Missing Chapters?** If the input video lacks YouTube chapters, it safely backs up into a single file output.

## 📄 License & Disclaimer

MIT License. Open source and available completely free.
**Disclaimer**: This setup relies on `yt-dlp`. Downloading streams is governed strictly by the hosting site’s Terms of service. Always own necessary licenses to download protected music.