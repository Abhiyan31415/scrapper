#!/usr/bin/env python3

import os
import random
from pathlib import Path

def generate_employee_filename(index):
    """Generate systematic employee filename following the pattern"""
    # Generate timestamp-like number (current pattern: 175861xxxx)
    base_timestamp = 1758610000 + (index * 100000) + random.randint(1000, 9999)
    
    # Generate random hash-like string
    hash_chars = 'abcdefghijklmnopqrstuvwxyz0123456789'
    hash_part = ''.join(random.choice(hash_chars) for _ in range(random.randint(8, 15)))
    
    # Generate employee ID
    employee_id = 1692930000 + (index * 1000) + random.randint(100, 999)
    
    return f"{base_timestamp}-{hash_part}-employee{employee_id}"

def rename_employee_files():
    """Rename employee files with systematic naming"""
    
    employees_dir = Path('downloaded_images/employees')
    
    if not employees_dir.exists():
        print(" Employees directory not found!")
        return
    
    # Get all files in the directory
    files = list(employees_dir.glob('*'))
    files = [f for f in files if f.is_file()]
    
    if not files:
        print(" No files found in employees directory!")
        return
    
    print(f"📁 Found {len(files)} employee photos to rename")
    print("🔄 Renaming files with systematic pattern...")
    print("-" * 50)
    
    renamed_files = []
    
    for index, file_path in enumerate(files, 1):
        old_name = file_path.name
        old_extension = file_path.suffix
        
        # Generate new filename
        new_base_name = generate_employee_filename(index)
        new_name = f"{new_base_name}{old_extension}"
        new_path = employees_dir / new_name
        
        try:
            # Rename the file
            file_path.rename(new_path)
            print(f"✅ {old_name:<40} → {new_name}")
            renamed_files.append({
                'old_name': old_name,
                'new_name': new_name,
                'index': index
            })
        except Exception as e:
            print(f" Failed to rename {old_name}: {str(e)}")
    
    print("-" * 50)
    print(f" Successfully renamed {len(renamed_files)} files")
    
    # Show the final list
    print(f"\n Final file list:")
    for item in renamed_files:
        print(f"   {item['new_name']}")
    
    return renamed_files

if __name__ == "__main__":
    rename_employee_files()