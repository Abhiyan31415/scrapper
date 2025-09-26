#!/usr/bin/env python3

import json
import requests
import os
import urllib.parse
from pathlib import Path

def download_employee_photos():
    """Download employee photos from the JSON data"""
    
    # Load employee data
    with open('employees.json', 'r', encoding='utf-8') as f:
        employees = json.load(f)
    
    # Create employees directory
    employees_dir = Path('employees')
    employees_dir.mkdir(exist_ok=True)
    
    print(f"Found {len(employees)} employees in JSON")
    
    downloaded_count = 0
    skipped_count = 0
    
    for i, employee in enumerate(employees, 1):
        name = employee.get('name', f'Employee_{i}')
        photo_url = employee.get('photoUrl')
        
        if not photo_url:
            print(f"⚠️  Skipping {name} - No photo URL")
            skipped_count += 1
            continue
        
        print(f"📥 [{i}/{len(employees)}] Downloading photo for: {name}")
        
        try:
            # Get file extension from URL
            parsed_url = urllib.parse.urlparse(photo_url)
            path_parts = parsed_url.path.split('.')
            if len(path_parts) > 1:
                extension = path_parts[-1].split('?')[0]  # Remove query params
            else:
                extension = 'jpg'  # default extension
            
            # Clean filename - remove special characters and spaces
            clean_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).rstrip()
            clean_name = clean_name.replace(' ', '_')
            filename = f"{clean_name}.{extension}"
            filepath = employees_dir / filename
            
            # Download the image
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(photo_url, headers=headers, timeout=30)
            response.raise_for_status()
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            file_size = len(response.content)
            print(f"✅ Downloaded: {filename} ({file_size} bytes)")
            downloaded_count += 1
            
        except Exception as e:
            print(f"❌ Failed to download photo for {name}: {str(e)}")
            skipped_count += 1
    
    print(f"\n📊 Summary:")
    print(f"✅ Downloaded: {downloaded_count} photos")
    print(f"⚠️  Skipped: {skipped_count} photos")
    print(f"📁 All photos saved in: {employees_dir.absolute()}")

if __name__ == "__main__":
    download_employee_photos()