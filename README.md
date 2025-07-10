# YouTube to MP3 Downloader

A full-stack web application that downloads YouTube videos and splits them into MP3 tracks based on video chapters.

## Features

- 🎵 Download YouTube videos as high-quality MP3
- 📂 Split audio into individual tracks based on video chapters
- 🎨 Modern Vue 3 + TypeScript + Tailwind CSS frontend
- ⚡ FastAPI backend with automatic chapter detection
- 📱 Responsive design with loading states
- 🔗 Direct download links for each track

## Tech Stack

### Frontend
- **Vue 3** with Composition API
- **TypeScript** for type safety
- **Vite** for fast development and building
- **Tailwind CSS** for styling
- **Axios** for HTTP requests

### Backend
- **FastAPI** for REST API
- **Python 3** with subprocess management
- **yt-dlp** for YouTube video downloading
- **ffmpeg** for audio processing and chapter splitting

## Project Structure

```
album-maker/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── videoToMp3.py        # YouTube download and processing script
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── YoutubeDownloader.vue
│   │   ├── App.vue
│   │   └── main.ts
│   ├── package.json
│   ├── vite.config.ts
│   └── tailwind.config.js
└── README.md
```

## Prerequisites

- **Python 3.8+**
- **Node.js 16+**
- **ffmpeg** (for audio processing)
- **yt-dlp** (will be installed via pip)

## Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd album-maker
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install ffmpeg (Ubuntu/Debian)
sudo apt update && sudo apt install ffmpeg

# Or on macOS with Homebrew:
brew install ffmpeg
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env
```

## Configuration

### Environment Variables

Create `frontend/.env`:
```env
VITE_API_URL=http://localhost:8000
```

## Running the Application

### 1. Start the Backend

```bash
cd backend
source venv/bin/activate  # If not already activated
uvicorn main:app --reload
```

The backend will be available at `http://localhost:8000`

### 2. Start the Frontend

```bash
cd frontend
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Usage

1. **Open the application** in your browser at `http://localhost:5173`
2. **Paste a YouTube URL** that has chapters/timestamps
3. **Click Download** and wait for processing
4. **Download individual tracks** by clicking on the track names

## How It Works

1. **Video Download**: The backend downloads the complete video as MP3 using `yt-dlp`
2. **Chapter Detection**: Extracts chapter information from the video metadata
3. **Audio Splitting**: Uses `ffmpeg` to split the audio into individual tracks based on chapter timestamps
4. **File Organization**: Creates a folder with the video name and saves all tracks inside
5. **Download Links**: Frontend displays clickable links for each track

## API Endpoints

- `POST /download` - Process YouTube URL and return track information
- `GET /downloaded/{video_folder}/{filename}` - Download individual MP3 files

## Development

### Backend Development
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Building for Production
```bash
cd frontend
npm run build
```

## Troubleshooting

### Common Issues

1. **"yt-dlp not found"**
   ```bash
   pip install -U yt-dlp
   ```

2. **"ffmpeg not found"**
   ```bash
   # Ubuntu/Debian
   sudo apt install ffmpeg
   
   # macOS
   brew install ffmpeg
   ```

3. **CORS errors**
   - Ensure the backend is running on `http://localhost:8000`
   - Check that the frontend `.env` has the correct `VITE_API_URL`

4. **No chapters found**
   - The video must have chapters/timestamps defined
   - Try a different YouTube video with chapters

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Disclaimer

This tool is for personal use only. Please respect YouTube's terms of service and copyright laws. Only download content you have permission to use. 