#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bilibili Video Downloader - 哔哩哔哩视频下载工具
A simple tool to download Bilibili videos in MP4 format.

Usage:
    python bilibili_downloader.py <BV_ID> [quality]
    
Examples:
    python bilibili_downloader.py BV1xx411x7hD
    python bilibili_downloader.py BV1xx411x7hD 720p
    
Supported qualities: 360p, 480p, 720p, 1080p (default)
"""

import sys
import os
import re
import json
import shutil
import urllib.request
import urllib.parse
import subprocess
from pathlib import Path


class BilibiliDownloader:
    """Bilibili video downloader class"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Referer': 'https://www.bilibili.com',
        }
        self.download_dir = Path('downloads')
        self.download_dir.mkdir(exist_ok=True)
        self.ffmpeg_path = self._find_ffmpeg()

    def _find_ffmpeg(self) -> str:
        """Find ffmpeg executable in system"""
        # Check if ffmpeg is in PATH
        if shutil.which('ffmpeg'):
            return 'ffmpeg'
        
        # Check common installation paths
        common_paths = [
            'C:/Program Files/EVCapture/ffmpeg.exe',
            'C:/Program Files/ffmpeg/bin/ffmpeg.exe',
            'C:/Program Files (x86)/ffmpeg/bin/ffmpeg.exe',
            'D:/ffmpeg/bin/ffmpeg.exe',
            'D:/ffmpeg/ffmpeg.exe',
        ]
        
        for path in common_paths:
            if Path(path).exists():
                return path
        
        return 'ffmpeg'

    def _run_ffmpeg(self, args: list, timeout: int = 300):
        """Run ffmpeg command"""
        cmd = [self.ffmpeg_path] + args
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            return result.returncode == 0, result
        except subprocess.TimeoutExpired:
            return False, None
        except Exception as e:
            print(f"❌ ffmpeg execution failed: {e}")
            return False, None

    def get_video_info(self, bvid: str) -> dict:
        """Fetch video information from Bilibili API"""
        api_url = f'https://api.bilibili.com/x/web-interface/view?bvid={bvid}'
        req = urllib.request.Request(api_url, headers=self.headers)
        
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode('utf-8'))
                
                if data.get('code') != 0:
                    print(f"❌ Failed to get video info: {data.get('message', 'Unknown error')}")
                    return None
                
                return data['data']
        except Exception as e:
            print(f"❌ Network request failed: {e}")
            return None

    def get_download_url(self, bvid: str, cid: int, quality: int = 80) -> dict:
        """Get video download URLs"""
        api_url = f'https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={cid}&qn={quality}&fnval=16&fnver=0&fourk=1'
        req = urllib.request.Request(api_url, headers=self.headers)
        
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode('utf-8'))
                
                if data.get('code') != 0:
                    print(f"❌ Failed to get download URL: {data.get('message', 'Unknown error')}")
                    return None
                
                return data['data']
        except Exception as e:
            print(f"❌ Network request failed: {e}")
            return None

    def get_quality_options(self) -> dict:
        """Get available quality options"""
        return {
            '360p': 16,
            '480p': 32,
            '720p': 64,
            '1080p': 80,
        }

    def download_with_progress(self, url: str, filepath: Path, title: str = ""):
        """Download file with progress bar"""
        req = urllib.request.Request(url, headers=self.headers)
        
        try:
            print(f"📥 Downloading: {title or filepath.name}")
            
            with urllib.request.urlopen(req, timeout=60) as response:
                total_size = int(response.headers.get('Content-Length', 0))
                downloaded = 0
                chunk_size = 8192
                
                with open(filepath, 'wb') as f:
                    while True:
                        chunk = response.read(chunk_size)
                        if not chunk:
                            break
                        f.write(chunk)
                        downloaded += len(chunk)
                        
                        if total_size > 0:
                            percent = (downloaded / total_size) * 100
                            speed = downloaded / 1024 / 1024
                            print(f"\r   Progress: {percent:.1f}% ({speed:.1f} MB)", end='', flush=True)
            
            print()
            return filepath
            
        except Exception as e:
            print(f"\n❌ Download failed: {e}")
            if filepath.exists():
                filepath.unlink()
            return None

    def merge_with_ffmpeg(self, video_path: Path, audio_path: Path, output_path: Path):
        """Merge video and audio using ffmpeg"""
        print(f"🔧 Merging video and audio...")
        
        success, result = self._run_ffmpeg([
            '-i', str(video_path),
            '-i', str(audio_path),
            '-c', 'copy',
            '-y',
            str(output_path)
        ])
        
        if success:
            print(f"✅ Merge completed: {output_path}")
            return output_path
        else:
            error_msg = result.stderr[:500] if result else "Unknown error"
            print(f"❌ Merge failed: {error_msg}")
            return None

    def convert_to_mp4(self, input_path: Path, output_path: Path):
        """Convert video to MP4 format"""
        print(f"🔧 Converting to MP4...")
        
        success, result = self._run_ffmpeg([
            '-i', str(input_path),
            '-c', 'copy',
            '-y',
            str(output_path)
        ])
        
        if success:
            print(f"✅ Conversion completed: {output_path}")
            return output_path
        else:
            print(f"❌ Conversion failed, trying re-encode...")
            success, result = self._run_ffmpeg([
                '-i', str(input_path),
                '-c:v', 'libx264',
                '-c:a', 'aac',
                '-y',
                str(output_path)
            ])
            
            if success:
                print(f"✅ Conversion completed: {output_path}")
                return output_path
            else:
                error_msg = result.stderr[:500] if result else "Unknown error"
                print(f"❌ Conversion failed: {error_msg}")
                return None

    def download_video(self, bvid: str, quality_str: str = '1080p', has_ffmpeg: bool = True):
        """Main download function"""
        print(f"\n{'='*60}")
        print(f"🎬 Bilibili Video Downloader (MP4)")
        print(f"{'='*60}")
        print(f"📋 BV ID: {bvid}")
        print(f"🎯 Quality: {quality_str}")
        
        quality_options = self.get_quality_options()
        quality = quality_options.get(quality_str, 80)
        
        # Get video info
        print(f"\n🔍 Fetching video information...")
        video_info = self.get_video_info(bvid)
        
        if not video_info:
            return False
        
        title = video_info['title']
        cid = video_info['cid']
        duration = video_info['duration']
        owner = video_info['owner']['name']
        
        # Clean filename
        safe_title = re.sub(r'[\\/:*?"<>|]', '_', title)
        
        print(f"✅ Success!")
        print(f"   Title: {title}")
        print(f"   Uploader: {owner}")
        print(f"   Duration: {duration // 60}:{duration % 60:02d}")
        
        # Get download URL
        print(f"\n🔍 Getting download URL...")
        play_data = self.get_download_url(bvid, cid, quality)
        
        if not play_data:
            return False
        
        output_filename = f"{safe_title}_{bvid}.mp4"
        output_path = self.download_dir / output_filename
        
        # Handle DASH format (video + audio separate)
        if 'dash' in play_data:
            print(f"✅ Success (DASH format - MP4)")
            
            dash_data = play_data['dash']
            video_list = dash_data.get('video', [])
            audio_list = dash_data.get('audio', [])
            
            if not video_list:
                print("❌ No video stream found")
                return False
            
            video_url = video_list[0]['baseUrl']
            video_temp = self.download_dir / f"temp_video_{bvid}.m4s"
            
            # Download video
            result = self.download_with_progress(video_url, video_temp, f"{title} [Video]")
            if not result:
                return False
            
            if audio_list:
                audio_url = audio_list[0]['baseUrl']
                audio_temp = self.download_dir / f"temp_audio_{bvid}.m4s"
                
                # Download audio
                result = self.download_with_progress(audio_url, audio_temp, f"{title} [Audio]")
                if not result:
                    video_temp.unlink()
                    return False
                
                # Merge
                if has_ffmpeg:
                    result = self.merge_with_ffmpeg(video_temp, audio_temp, output_path)
                    audio_temp.unlink()
                    video_temp.unlink()
                    if result:
                        print(f"\n🎉 Download successful! File: {output_path}")
                        return True
                    else:
                        return False
                else:
                    print(f"⚠️  ffmpeg not installed, cannot merge!")
                    print(f"   Temporary files saved:")
                    print(f"   - Video: {video_temp}")
                    print(f"   - Audio: {audio_temp}")
                    print(f"\n   Please install ffmpeg and run:")
                    print(f'   ffmpeg -i "{video_temp}" -i "{audio_temp}" -c copy "{output_path}"')
                    return True
            else:
                print(f"\n⚠️ No audio track found, saving video only...")
                result = self.convert_to_mp4(video_temp, output_path)
                video_temp.unlink()
                
                if result:
                    print(f"\n🎉 Download successful! File: {output_path}")
                    return True
                else:
                    return False
        
        # Handle direct download format (usually FLV)
        elif 'durl' in play_data:
            print(f"✅ Success (Direct download format)")
            
            durl_list = play_data['durl']
            if not durl_list:
                print("❌ No download URL found")
                return False
            
            download_url = durl_list[0]['url']
            flv_path = self.download_dir / f"{safe_title}_{bvid}.flv"
            
            result = self.download_with_progress(download_url, flv_path, title)
            if not result:
                return False
            
            # Convert to MP4
            print(f"\n🔧 Converting to MP4...")
            result = self.convert_to_mp4(flv_path, output_path)
            flv_path.unlink()
            
            if result:
                print(f"\n🎉 Download successful! File: {output_path}")
                return True
            else:
                return False
        
        else:
            print("❌ Unknown video format")
            return False


def print_usage():
    """Print usage information"""
    print("Bilibili Video Downloader")
    print("=" * 50)
    print("Usage:")
    print("  python bilibili_downloader.py <BV_ID> [quality]")
    print()
    print("Examples:")
    print("  python bilibili_downloader.py BV1xx411x7hD")
    print("  python bilibili_downloader.py BV1xx411x7hD 720p")
    print()
    print("Supported qualities: 360p, 480p, 720p, 1080p (default)")
    print()
    print("How to get BV ID:")
    print("  1. Open a Bilibili video page")
    print("  2. Copy the BV ID from the URL")
    print("  3. Example: https://www.bilibili.com/video/BV1xx411x7hD")
    print("              The BV ID is: BV1xx411x7hD")


def main():
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)
    
    bvid = sys.argv[1]
    quality = sys.argv[2] if len(sys.argv) > 2 else '1080p'
    
    # Validate BV ID format
    if not re.match(r'^BV[0-9a-zA-Z]{10}$', bvid):
        print(f"❌ Invalid BV ID format: {bvid}")
        print("   BV ID should start with 'BV' followed by 10 characters")
        sys.exit(1)
    
    # Initialize downloader
    downloader = BilibiliDownloader()
    
    # Check ffmpeg
    if downloader.ffmpeg_path != 'ffmpeg' or shutil.which('ffmpeg'):
        print(f"✅ ffmpeg found: {downloader.ffmpeg_path}")
        has_ffmpeg = True
    else:
        has_ffmpeg = False
        print("⚠️  ffmpeg not detected")
        print()
        print("=" * 60)
        print("📌 ffmpeg Installation Guide (Windows)")
        print("=" * 60)
        print()
        print("Method 1: Using package manager (Recommended)")
        print("   1. Install winget: https://github.com/microsoft/winget-cli")
        print("   2. Run: winget install ffmpeg")
        print()
        print("Method 2: Direct download")
        print("   1. Visit: https://www.gyan.dev/ffmpeg/builds/")
        print("   2. Download ffmpeg-release-git-full.exe.xz")
        print("   3. Extract to any directory (e.g., D:\\ffmpeg)")
        print("   4. Add bin directory to system PATH")
        print()
        print("Method 3: Portable version")
        print("   1. Download from: https://www.gyan.dev/ffmpeg/builds/")
        print("   2. Extract and run: ffmpeg.exe -version")
        print()
        print("=" * 60)
        print()
    
    # Start download
    success = downloader.download_video(bvid, quality, has_ffmpeg)
    
    if success:
        print(f"\n🎉 All done!")
    else:
        print(f"\n💔 Download failed")
        sys.exit(1)


if __name__ == '__main__':
    main()
