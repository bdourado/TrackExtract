import sys
import subprocess
import os
import json
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, ID3NoHeaderError

def apply_metadata(file_path, title, artist, album, track_number):
    try:
        audio = EasyID3(file_path)
    except ID3NoHeaderError:
        tags = ID3()
        tags.save(file_path)
        audio = EasyID3(file_path)
    
    audio['title'] = title
    audio['artist'] = artist
    audio['album'] = album
    audio['tracknumber'] = str(track_number)
    audio.save()

def download_mp3(video_url, output_dir):
    # Ensure output_dir is an absolute path
    output_dir = os.path.abspath(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    
    # First, download the complete video as MP3
    temp_file = os.path.join(output_dir, "temp_audio.mp3")
    download_cmd = [
        "yt-dlp",
        video_url,
        "--no-playlist",
        "-x", "--audio-format", "mp3",
        "--audio-quality", "0",
        "--extract-audio",
        "--format", "bestaudio/best",
        "-o", temp_file
    ]
    
    # Execute command in script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    subprocess.run(download_cmd, check=True, cwd=script_dir)
    
    # Get chapter information
    chapters_cmd = [
        "yt-dlp",
        video_url,
        "--dump-json"
    ]
    
    result = subprocess.run(chapters_cmd, capture_output=True, text=True, check=True, cwd=script_dir)
    video_info = json.loads(result.stdout)
    
    artist_name = video_info.get('uploader') or video_info.get('channel', 'Unknown')
    
    # Create folder with video name
    video_title = video_info.get('title', 'Unknown')
    # Clean invalid characters for folder name
    video_title = "".join(c for c in video_title if c.isalnum() or c in (' ', '-', '_')).rstrip()
    video_folder = os.path.join(output_dir, video_title)
    os.makedirs(video_folder, exist_ok=True)
    
    # Process chapters if they exist
    chapters = video_info.get('chapters', [])
    if chapters:
        for i, chapter in enumerate(chapters, 1):
            start_time = chapter.get('start_time', 0)
            end_time = chapter.get('end_time', 0)
            title = chapter.get('title', f'Chapter {i}')
            
            # Clean invalid characters for filename
            title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).rstrip()
            
            output_file = os.path.join(video_folder, f"{i:02d}-{title}.mp3")
            
            # Cut audio using ffmpeg
            if end_time > start_time:
                ffmpeg_cmd = [
                    "ffmpeg",
                    "-i", temp_file,
                    "-ss", str(start_time),
                    "-to", str(end_time),
                    "-c", "copy",
                    output_file,
                    "-y"
                ]
                subprocess.run(ffmpeg_cmd, check=True)
                
                # Apply ID3 tags
                apply_metadata(output_file, title, artist_name, video_title, i)
        
        # Remove temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)
    else:
        output_file = os.path.join(video_folder, f"01-{video_title}.mp3")
        if os.path.exists(temp_file):
            os.rename(temp_file, output_file)
            
            # Apply ID3 tags
            apply_metadata(output_file, video_title, artist_name, video_title, 1)
    
    return video_title

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python videoToMp3.py <video_url> <output_dir>")
        sys.exit(1)
    video_url = sys.argv[1]
    output_dir = sys.argv[2]
    download_mp3(video_url, output_dir) 