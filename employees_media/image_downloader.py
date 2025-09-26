#!/usr/bin/env python3
"""
Image Downloader Script
Downloads images from URLs scraped by media_scraper.py and organizes them into folders
"""

import os
import requests
import re
from urllib.parse import urlparse, unquote
import time
from datetime import datetime
import json
import hashlib
from pathlib import Path

class ImageDownloader:
    def __init__(self, base_dir="downloaded_images"):
        """Initialize the image downloader"""
        self.base_dir = base_dir
        self.folders = ['gallery', 'logos', 'sliders', 'misc']
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.downloaded_count = 0
        self.failed_count = 0
        self.download_log = []
        
        # Create directory structure
        self.setup_directories()
    
    def setup_directories(self):
        """Create the directory structure for organizing images"""
        for folder in self.folders:
            folder_path = os.path.join(self.base_dir, folder)
            os.makedirs(folder_path, exist_ok=True)
            print(f"Created/verified directory: {folder_path}")
    
    def sanitize_filename(self, filename):
        """Sanitize filename for safe storage"""
        # Remove URL encoding
        filename = unquote(filename)
        # Remove invalid characters for filesystem
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        # Remove multiple spaces and replace with single underscore
        filename = re.sub(r'\s+', '_', filename)
        # Remove leading/trailing dots and spaces
        filename = filename.strip('. ')
        return filename[:200]  # Limit length
    
    def get_file_extension(self, url, content_type=None):
        """Get file extension from URL or content type"""
        parsed_url = urlparse(url)
        path = parsed_url.path
        
        # Try to get extension from URL
        if '.' in path:
            ext = os.path.splitext(path)[1].lower()
            if ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg']:
                return ext
        
        # Try to get extension from content type
        if content_type:
            content_type_map = {
                'image/jpeg': '.jpg',
                'image/jpg': '.jpg',
                'image/png': '.png',
                'image/gif': '.gif',
                'image/webp': '.webp',
                'image/svg+xml': '.svg'
            }
            return content_type_map.get(content_type.lower(), '.jpg')
        
        return '.jpg'  # Default extension
    
    def download_image(self, url, folder, original_name=None):
        """Download a single image"""
        try:
            print(f"Downloading: {url}")
            
            # Make request
            response = self.session.get(url, timeout=30, stream=True)
            response.raise_for_status()
            
            # Get content type
            content_type = response.headers.get('content-type', '')
            
            # Generate filename
            if original_name:
                filename = self.sanitize_filename(original_name)
            else:
                parsed_url = urlparse(url)
                filename = os.path.basename(parsed_url.path)
                filename = self.sanitize_filename(filename) if filename else 'image'
            
            # Ensure proper extension
            if not os.path.splitext(filename)[1]:
                filename += self.get_file_extension(url, content_type)
            
            # Create full path
            file_path = os.path.join(self.base_dir, folder, filename)
            
            # Handle duplicate filenames
            counter = 1
            original_path = file_path
            while os.path.exists(file_path):
                name, ext = os.path.splitext(original_path)
                file_path = f"{name}_{counter}{ext}"
                counter += 1
            
            # Download and save
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            
            # Get file size
            file_size = os.path.getsize(file_path)
            
            print(f" Downloaded: {filename} ({file_size} bytes) -> {folder}/")
            
            self.downloaded_count += 1
            self.download_log.append({
                'url': url,
                'filename': filename,
                'folder': folder,
                'file_path': file_path,
                'size': file_size,
                'content_type': content_type,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
            
            return True
            
        except requests.RequestException as e:
            print(f" Failed to download {url}: {e}")
            self.failed_count += 1
            self.download_log.append({
                'url': url,
                'filename': original_name or 'unknown',
                'folder': folder,
                'error': str(e),
                'status': 'failed',
                'timestamp': datetime.now().isoformat()
            })
            return False
        except Exception as e:
            print(f" Unexpected error downloading {url}: {e}")
            self.failed_count += 1
            return False
    
    def parse_sql_file(self, sql_file_path):
        """Parse the SQL file to extract URLs and folder information"""
        images_data = []
        
        try:
            with open(sql_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Find all INSERT statements
            insert_pattern = r"INSERT INTO media.*?VALUES\s*\((.*?)\);"
            matches = re.findall(insert_pattern, content, re.DOTALL | re.IGNORECASE)
            
            for match in matches:
                # Split values (this is a simplified parser)
                # Remove extra whitespace and quotes
                values = [v.strip().strip("'\"") for v in match.split("',")]
                
                if len(values) >= 3:
                    try:
                        # Expected order: fileName, originalName, url, fileId, ...
                        file_name = values[0].strip("'\"")
                        original_name = values[1].strip("'\"")
                        url = values[2].strip("'\"")
                        folder = values[7].strip("'\"") if len(values) > 7 else 'misc'  # folder is at index 7
                        
                        # Skip NULL values
                        if url.upper() != 'NULL' and url.startswith('http'):
                            images_data.append({
                                'url': url,
                                'original_name': original_name,
                                'file_name': file_name,
                                'folder': folder
                            })
                    except Exception as e:
                        print(f"Error parsing values: {e}")
                        continue
            
            print(f"Found {len(images_data)} images to download")
            return images_data
            
        except Exception as e:
            print(f"Error reading SQL file: {e}")
            return []
    
    def download_from_sql_file(self, sql_file_path):
        """Download all images from the SQL file"""
        images_data = self.parse_sql_file(sql_file_path)
        
        if not images_data:
            print("No images found to download")
            return
        
        print(f"Starting download of {len(images_data)} images...")
        print("=" * 60)
        
        for i, image_data in enumerate(images_data, 1):
            print(f"[{i}/{len(images_data)}]", end=" ")
            
            folder = image_data['folder']
            # Ensure folder exists in our predefined list
            if folder not in self.folders:
                folder = 'misc'
            
            self.download_image(
                image_data['url'],
                folder,
                image_data['original_name']
            )
            
            # Add small delay to be respectful to the server
            time.sleep(0.5)
        
        # Print summary
        print("\n" + "=" * 60)
        print("DOWNLOAD SUMMARY")
        print("=" * 60)
        print(f" Successfully downloaded: {self.downloaded_count}")
        print(f" Failed downloads: {self.failed_count}")
        print(f" Images organized in: {self.base_dir}/")
        
        # Show folder statistics
        for folder in self.folders:
            folder_path = os.path.join(self.base_dir, folder)
            if os.path.exists(folder_path):
                count = len([f for f in os.listdir(folder_path) 
                           if os.path.isfile(os.path.join(folder_path, f))])
                print(f"   {folder}/: {count} images")
    
    def save_download_log(self):
        """Save download log to JSON file"""
        log_file = os.path.join(self.base_dir, 'download_log.json')
        with open(log_file, 'w', encoding='utf-8') as f:
            json.dump({
                'summary': {
                    'total_processed': len(self.download_log),
                    'successful': self.downloaded_count,
                    'failed': self.failed_count,
                    'timestamp': datetime.now().isoformat()
                },
                'downloads': self.download_log
            }, f, indent=2, ensure_ascii=False)
        print(f"📋 Download log saved to: {log_file}")

def main():
    """Main function"""
    print("  Image Downloader for Media Scraper")
    print("=" * 50)
    
    # Initialize downloader
    downloader = ImageDownloader()
    
    # SQL file path
    sql_file = "insert_media.sql"
    
    if not os.path.exists(sql_file):
        print(f" SQL file not found: {sql_file}")
        print("Please run media_scraper.py first to generate the SQL file")
        return
    
    # Download images
    try:
        downloader.download_from_sql_file(sql_file)
        downloader.save_download_log()
    except KeyboardInterrupt:
        print("\n  Download interrupted by user")
    except Exception as e:
        print(f" Unexpected error: {e}")

if __name__ == "__main__":
    main()