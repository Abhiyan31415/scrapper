#!/usr/bin/env python3
"""
File organizer and SQL updater
Reorganizes downloaded images and updates the SQL file with correct paths
"""

import os
import shutil
import re
from pathlib import Path

def reorganize_images():
    """Reorganize images into correct folders based on their intended purpose"""
    base_dir = "downloaded_images"
    
    # Define which files should go in which folders
    file_mappings = {
        # Logo files
        "logos/Nepal_Gov_Logo.png": "downloaded_images/logos/Nepal_Gov_Logo.png",
        "logos/Nepal_Gov_Logo_app.png": "downloaded_images/logos/Nepal_Gov_Logo_app.png", 
        "logos/narc_logo.png": "downloaded_images/logos/narc_logo.png",
        
        # Gallery files (move from misc to gallery)
        "gallery/औजार.jpg": "downloaded_images/misc/औजार.jpg",
        "gallery/बालि_उपचार_शिभिर.jpg": "downloaded_images/misc/बालि_उपचार_शिभिर.jpg",
        "gallery/mushroom_को_विउ_(spawn)_तयार_गारि_रहेको.jpg": "downloaded_images/misc/mushroom_को_विउ_(spawn)_तयार_गारि_रहेको.jpg",
        "gallery/plant_clinic.jpg": "downloaded_images/misc/plant_clinic.jpg",
        "gallery/कार्यालय.jpg": "downloaded_images/misc/कार्यालय.jpg",
        
        # Slider files (move from misc to sliders)
        "sliders/ppl_siraha_slider2.jpg": "downloaded_images/misc/ppl_siraha_slider2.jpg",
        "sliders/slider_for_ppl_madheshedited1_0.png": "downloaded_images/misc/slider_for_ppl_madheshedited1_0.png",
        
        # Misc files (keep in misc)
        "misc/1039074932napal-flag-gif_new.gif": "downloaded_images/misc/1039074932napal-flag-gif_new.gif",
        "misc/YvxqKQkoDPvHFuq2JFEBQB6gsFejBtJsmQhga5h5.jpg": "downloaded_images/misc/YvxqKQkoDPvHFuq2JFEBQB6gsFejBtJsmQhga5h5.jpg",
        "misc/sctGgMjQTbKcJ0tVfvegdWuVYeP3XECOuNPrrNaB.jpg": "downloaded_images/misc/sctGgMjQTbKcJ0tVfvegdWuVYeP3XECOuNPrrNaB.jpg"
    }
    
    # Move files to correct locations
    for target_path, source_path in file_mappings.items():
        if os.path.exists(source_path):
            target_full_path = os.path.join(base_dir, target_path.split('/', 1)[1])
            target_dir = os.path.dirname(target_full_path)
            
            # Create target directory if it doesn't exist
            os.makedirs(target_dir, exist_ok=True)
            
            # Only move if not already in the right place
            if source_path != target_full_path:
                try:
                    shutil.move(source_path, target_full_path)
                    print(f"Moved: {source_path} -> {target_full_path}")
                except Exception as e:
                    print(f"Error moving {source_path}: {e}")
    
    return file_mappings

def update_sql_file():
    """Update the SQL file with correct filenames"""
    sql_file = "insert_media.sql"
    updated_sql_file = "insert_media_updated.sql"
    
    # URL to actual filename mapping
    url_to_filename = {
        "https://ppl.madhesh.gov.np/sites/default/files/inline-images/Nepal_Gov_Logo.png": "logos/Nepal_Gov_Logo.png",
        "https://ppl.madhesh.gov.np/sites/default/files/inline-images/1039074932napal-flag-gif%20new%20%281%29.gif": "misc/1039074932napal-flag-gif_new.gif",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/gallery_thumb/public/2025-09/%E0%A4%94%E0%A4%9C%E0%A4%BE%E0%A4%B0.jpg?itok=DXn-W6oB": "gallery/औजार.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/gallery_thumb/public/2025-09/%E0%A4%AC%E0%A4%BE%E0%A4%B2%E0%A4%BF%20%E0%A4%89%E0%A4%AA%E0%A4%9A%E0%A4%BE%E0%A4%B0%20%E0%A4%B6%E0%A4%BF%E0%A4%AD%E0%A4%BF%E0%A4%B0.jpg?itok=d06gdR-1": "gallery/बालि_उपचार_शिभिर.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/gallery_thumb/public/2025-09/mushroom%20%E0%A4%95%E0%A5%8B%20%E0%A4%B5%E0%A4%BF%E0%A4%89%20%28spawn%29%20%E0%A4%A4%E0%A4%AF%E0%A4%BE%E0%A4%B0%20%E0%A4%97%E0%A4%BE%E0%A4%B0%E0%A4%BF%20%E0%A4%B0%E0%A4%B9%E0%A5%87%E0%A4%95%E0%A5%8B.jpg?itok=OestPJ7C": "gallery/mushroom_को_विउ_(spawn)_तयार_गारि_रहेको.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/gallery_thumb/public/2025-09/plant%20clinic.jpg?itok=TWo73-9w": "gallery/plant_clinic.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/gallery_thumb/public/2025-09/%E0%A4%95%E0%A4%BE%E0%A4%B0%E0%A5%8D%E0%A4%AF%E0%A4%BE%E0%A4%B2%E0%A4%AF.jpg?itok=JvczRek_": "gallery/कार्यालय.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/slide/public/2025-09/ppl%20siraha%20slider2.jpg?itok=Y4VSE6UE": "sliders/ppl_siraha_slider2.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/slide/public/2025-09/YvxqKQkoDPvHFuq2JFEBQB6gsFejBtJsmQhga5h5.jpg?itok=N_5JwMgs": "misc/YvxqKQkoDPvHFuq2JFEBQB6gsFejBtJsmQhga5h5.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/slide/public/2025-09/sctGgMjQTbKcJ0tVfvegdWuVYeP3XECOuNPrrNaB.jpg?itok=Q8rsfW4C": "misc/sctGgMjQTbKcJ0tVfvegdWuVYeP3XECOuNPrrNaB.jpg",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/slide/public/2025-09/slider%20for%20ppl%20madheshedited1_0.png?itok=4n_AJhI-": "sliders/slider_for_ppl_madheshedited1_0.png",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/useful_link_main/public/default_images/Nepal_Gov_Logo_app.png?itok=-11UtWbk": "logos/Nepal_Gov_Logo_app.png",
        "https://ppl.madhesh.gov.np/sites/default/files/styles/useful_link_main/public/2020-10/narc%20logo.png?itok=iLpaszEl": "logos/narc_logo.png"
    }
    
    # Read the original SQL file
    try:
        with open(sql_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Update each URL with the correct filename and folder
        updated_content = content
        for url, new_filename in url_to_filename.items():
            # Extract folder and filename
            folder = new_filename.split('/')[0]
            filename = new_filename.split('/', 1)[1]
            
            # Pattern to find the INSERT statement for this URL
            # Look for the specific URL and replace the fileName and folder values
            pattern = r"(INSERT INTO media.*?VALUES\s*\(')([^']*?)(',\s*')([^']*?)(',\s*')(" + re.escape(url) + r")(.*?',\s*')([^']*?)('.*?)"
            
            def replace_func(match):
                return (match.group(1) + new_filename + match.group(3) + filename + 
                       match.group(5) + match.group(6) + match.group(7) + folder + match.group(9))
            
            updated_content = re.sub(pattern, replace_func, updated_content, flags=re.DOTALL)
        
        # Write the updated SQL file
        with open(updated_sql_file, 'w', encoding='utf-8') as f:
            f.write(updated_content)
        
        print(f"Updated SQL file saved as: {updated_sql_file}")
        return updated_sql_file
        
    except Exception as e:
        print(f"Error updating SQL file: {e}")
        return None

def main():
    print(" Reorganizing images and updating SQL file...")
    print("=" * 50)
    
    # Step 1: Reorganize images
    print(" Reorganizing images into correct folders...")
    reorganize_images()
    
    # Step 2: Update SQL file
    print("\n Updating SQL file with correct filenames...")
    updated_file = update_sql_file()
    
    if updated_file:
        print(f" Process completed successfully!")
        print(f" Updated SQL file: {updated_file}")
        
        # Show final folder structure
        print("\n Final folder structure:")
        base_dir = "downloaded_images"
        for folder in ["logos", "gallery", "sliders", "misc"]:
            folder_path = os.path.join(base_dir, folder)
            if os.path.exists(folder_path):
                files = [f for f in os.listdir(folder_path) 
                        if os.path.isfile(os.path.join(folder_path, f))]
                print(f"   {folder}/: {len(files)} files")
                for file in sorted(files):
                    print(f"     - {file}")
    else:
        print(" Failed to update SQL file")

if __name__ == "__main__":
    main()