import re
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
import hashlib
import mimetypes
from urllib.parse import urljoin, urlparse
import os

def get_file_info_from_url(url):
    """Extract file information from URL"""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    # Extract original name and generate file ID
    original_name = filename
    if '?' in original_name:
        original_name = original_name.split('?')[0]
    
    # Generate file ID (hash of URL)
    file_id = hashlib.sha1(url.encode()).hexdigest()
    
    # Get content type
    content_type = mimetypes.guess_type(url)[0] or 'image/jpeg'
    
    return {
        'filename': filename,
        'original_name': original_name,
        'file_id': file_id,
        'content_type': content_type
    }

def get_image_metadata(url):
    """Get image metadata (placeholder - would need actual image processing)"""
    try:
        response = requests.head(url, timeout=10)
        size = int(response.headers.get('content-length', 0))
        return {
            'size': size,
            'metadata': {
                'format': 'jpeg',
                'width': 800,  # Placeholder values
                'height': 600,
                'channels': 3,
                'hasAlpha': False,
                'hasProfile': False
            }
        }
    except:
        return {
            'size': 0,
            'metadata': {}
        }

def determine_category_and_folder(img_src, alt_text, title):
    """Determine category and folder based on image source and text"""
    img_lower = img_src.lower()
    text_lower = (alt_text + ' ' + title).lower()
    
    if any(word in img_lower or word in text_lower for word in ['slider', 'banner', 'hero']):
        return 'sliders', 'image'
    elif any(word in img_lower or word in text_lower for word in ['logo', 'header', 'brand']):
        return 'logos', 'image'
    elif any(word in img_lower or word in text_lower for word in ['staff', 'employee', 'person']):
        return 'employees', 'image'
    elif any(word in img_lower or word in text_lower for word in ['gallery', 'photo']):
        return 'gallery', 'image'
    else:
        return 'misc', 'image'

def scrape_media_from_gallery(html_content, base_url="https://ppl.madhesh.gov.np"):
    """Scrape media data from photo gallery page"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    media_items = []
    
    # Find all images in the page
    images = soup.find_all('img')
    
    for index, img in enumerate(images):
        src = img.get('src')
        if not src:
            continue
            
        # Convert relative URLs to absolute
        if src.startswith('/'):
            src = base_url + src
        elif not src.startswith('http'):
            src = urljoin(base_url, src)
        
        # Skip very small images (likely icons)
        if any(skip in src.lower() for skip in ['icon', 'bullet', 'arrow', 'new_blink']):
            continue
            
        # Get image information
        file_info = get_file_info_from_url(src)
        image_meta = get_image_metadata(src)
        
        # Extract text information
        alt_text = img.get('alt', '').strip()
        title = img.get('title', '').strip()
        
        # Try to get title from parent elements
        if not title:
            parent = img.parent
            for _ in range(3):  # Check up to 3 levels up
                if parent:
                    if parent.name in ['a', 'figure', 'div']:
                        title_elem = parent.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'figcaption'])
                        if title_elem:
                            title = title_elem.get_text().strip()
                            break
                    parent = parent.parent
                else:
                    break
        
        # Determine folder and category
        folder, category = determine_category_and_folder(src, alt_text, title)
        
        # Generate tags based on content
        tags = []
        text_content = (alt_text + ' ' + title).lower()
        
        # Common tag patterns
        tag_patterns = {
            'agriculture': ['कृषि', 'agriculture', 'farming', 'crop'],
            'laboratory': ['प्रयोगशाला', 'laboratory', 'lab'],
            'staff': ['कर्मचारी', 'staff', 'employee', 'person'],
            'training': ['तालिम', 'training', 'workshop', 'शिविर'],
            'equipment': ['औजार', 'equipment', 'tool', 'machine'],
            'meeting': ['बैठक', 'meeting', 'conference'],
            'building': ['भवन', 'building', 'office', 'कार्यालय'],
            'gallery': ['gallery', 'photo', 'फोटो']
        }
        
        for tag, keywords in tag_patterns.items():
            if any(keyword in text_content for keyword in keywords):
                tags.append(tag)
        
        if not tags:
            tags.append('general')
        
        # Create media item
        media_item = {
            'id': None,  # Auto-generated
            'fileName': f"{folder}/{int(datetime.now().timestamp() * 1000)}-{file_info['filename']}",
            'originalName': file_info['original_name'],
            'url': src,
            'fileId': file_info['file_id'],
            'size': image_meta['size'],
            'contentType': file_info['content_type'],
            'uploadedBy': None,  # Would need to be set based on system user
            'folder': folder,
            'category': category,
            'altText': alt_text[:255] if alt_text else f"Image from {folder}",
            'title': title[:255] if title else f"Image {index + 1}",
            'description': f"Image scraped from photo gallery - {alt_text}" if alt_text else f"Gallery image {index + 1}",
            'tags': tags,
            'isPublic': True,
            'isActive': True,
            'metadata': image_meta['metadata'],
            'createdAt': datetime.now().isoformat(),
            'updatedAt': datetime.now().isoformat()
        }
        
        media_items.append(media_item)
    
    return media_items

def scrape_staff_media(html_content, base_url="https://ppl.madhesh.gov.np"):
    """Scrape media from staff page - employee photos"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    media_items = []
    
    # Find the staff table
    staff_table = soup.find('table', {'id': 'draggableviews-table-karamacaarai-vaivarana-page-1'})
    
    if staff_table:
        # Find all staff photo images in the table
        staff_images = staff_table.find_all('img')
        
        for index, img in enumerate(staff_images):
            src = img.get('src')
            if not src:
                continue
                
            # Convert relative URLs to absolute
            if src.startswith('/'):
                src = base_url + src
            elif not src.startswith('http'):
                src = urljoin(base_url, src)
            
            # Skip very small images (likely icons or placeholders)
            if any(skip in src.lower() for skip in ['icon', 'bullet', 'arrow', 'placeholder']):
                continue
                
            # Get image information
            file_info = get_file_info_from_url(src)
            image_meta = get_image_metadata(src)
            
            # Extract employee information from the row
            employee_row = img.find_parent('tr')
            employee_name = "Employee"
            employee_position = "Staff"
            
            if employee_row:
                cells = employee_row.find_all('td')
                if len(cells) >= 2:
                    employee_name = cells[0].get_text().strip() or f"Employee {index+1}"
                    employee_position = cells[1].get_text().strip() or "Staff"
            
            # Extract text information
            alt_text = img.get('alt', '').strip() or f"Photo of {employee_name}"
            title = img.get('title', '').strip() or f"{employee_name} - {employee_position}"
            
            # All staff photos go to employees folder
            folder = "employees"
            category = "image"
            
            # Generate tags for employee photos
            tags = ['employees', 'staff', 'personnel', 'team']
            
            # Add position-specific tags
            position_lower = employee_position.lower()
            if any(word in position_lower for word in ['officer', 'अधिकृत']):
                tags.append('officer')
            if any(word in position_lower for word in ['assistant', 'सहायक']):
                tags.append('assistant')
            if any(word in position_lower for word in ['chief', 'प्रमुख']):
                tags.append('chief')
            
            # Create media item
            media_item = {
                'id': None,  # Auto-generated
                'fileName': f"{folder}/{int(datetime.now().timestamp() * 1000)}-{file_info['filename']}",
                'originalName': file_info['original_name'],
                'url': src,
                'fileId': file_info['file_id'],
                'size': image_meta['size'],
                'contentType': file_info['content_type'],
                'uploadedBy': None,  # Auto-filled
                'folder': folder,
                'category': category,
                'altText': alt_text,
                'title': title,
                'description': f"Employee photo: {employee_name} - {employee_position}",
                'tags': tags,
                'isPublic': True,
                'isActive': True,
                'metadata': image_meta['metadata'],
                'createdAt': datetime.now().isoformat(),
                'updatedAt': datetime.now().isoformat()
            }
            
            media_items.append(media_item)
    
    return media_items

def scrape_homepage_media(html_content, base_url="https://ppl.madhesh.gov.np"):
    """Scrape media from homepage including sliders and logos"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    media_items = []
    
    # Find slider images
    slider_images = soup.find_all('img', class_=re.compile(r'slider|slide|banner', re.I))
    
    # Find logo images
    logo_images = soup.find_all('img', src=re.compile(r'logo|header', re.I))
    
    # Find gallery preview images
    gallery_section = soup.find('div', string=re.compile(r'फोटो ग्यालरी|photo.*gallery', re.I))
    if gallery_section:
        gallery_parent = gallery_section.parent
        if gallery_parent:
            gallery_images = gallery_parent.find_all('img')
        else:
            gallery_images = []
    else:
        gallery_images = []
    
    all_images = slider_images + logo_images + gallery_images
    
    for index, img in enumerate(all_images):
        src = img.get('src')
        if not src:
            continue
            
        # Convert relative URLs to absolute
        if src.startswith('/'):
            src = base_url + src
        elif not src.startswith('http'):
            src = urljoin(base_url, src)
        
        # Skip duplicates and small images
        if any(skip in src.lower() for skip in ['icon', 'bullet', 'arrow', 'new_blink']):
            continue
            
        # Get image information
        file_info = get_file_info_from_url(src)
        image_meta = get_image_metadata(src)
        
        # Extract text information
        alt_text = img.get('alt', '').strip()
        title = img.get('title', '').strip()
        
        # Determine folder and category based on image characteristics
        folder, category = determine_category_and_folder(src, alt_text, title)
        
        # Generate appropriate tags
        tags = [folder]
        if 'slider' in folder:
            tags.extend(['banner', 'homepage'])
        elif 'logo' in folder:
            tags.extend(['branding', 'header'])
        elif 'gallery' in folder:
            tags.extend(['photo', 'showcase'])
        
        # Create media item
        media_item = {
            'id': None,
            'fileName': f"{folder}/{int(datetime.now().timestamp() * 1000)}-{file_info['filename']}",
            'originalName': file_info['original_name'],
            'url': src,
            'fileId': file_info['file_id'],
            'size': image_meta['size'],
            'contentType': file_info['content_type'],
            'uploadedBy': None,
            'folder': folder,
            'category': category,
            'altText': alt_text[:255] if alt_text else f"{folder.title()} image",
            'title': title[:255] if title else f"{folder.title()} Image {index + 1}",
            'description': f"Image from {folder} section - {alt_text}" if alt_text else f"{folder.title()} image {index + 1}",
            'tags': tags,
            'isPublic': True,
            'isActive': True,
            'metadata': image_meta['metadata'],
            'createdAt': datetime.now().isoformat(),
            'updatedAt': datetime.now().isoformat()
        }
        
        media_items.append(media_item)
    
    return media_items

def save_media_to_json(media_items, filename='media.json'):
    """Save media data to JSON file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(media_items, f, ensure_ascii=False, indent=2)
    print(f"Media data saved to {filename}")

def generate_media_sql_insert(media_items):
    """Generate SQL INSERT statements for media table"""
    sql_statements = []
    
    for media in media_items:
        # Escape single quotes in strings
        def escape_sql_string(s):
            if s is None:
                return 'NULL'
            escaped = str(s).replace("'", "''")
            return f"'{escaped}'"
        
        values = []
        values.append(escape_sql_string(media['fileName']))
        values.append(escape_sql_string(media['originalName']))
        values.append(escape_sql_string(media['url']))
        values.append(escape_sql_string(media['fileId']))
        values.append(str(media['size']))
        values.append(escape_sql_string(media['contentType']))
        values.append('NULL')  # uploadedBy - needs to be set manually
        values.append(escape_sql_string(media['folder']))
        values.append(escape_sql_string(media['category']))
        values.append(escape_sql_string(media['altText']))
        values.append(escape_sql_string(media['title']))
        values.append(escape_sql_string(media['description']))
        values.append(f"ARRAY{media['tags']}")  # PostgreSQL array syntax
        values.append(str(media['isPublic']).lower())
        values.append(str(media['isActive']).lower())
        values.append(f"'{json.dumps(media['metadata'])}'::jsonb")
        values.append(f"'{media['createdAt']}'")
        values.append(f"'{media['updatedAt']}'")
        
        sql = f"""INSERT INTO media (fileName, originalName, url, fileId, size, contentType, uploadedBy, folder, category, altText, title, description, tags, isPublic, isActive, metadata, createdAt, updatedAt) 
VALUES ({', '.join(values)});"""
        
        sql_statements.append(sql)
    
    return sql_statements

# Main execution
if __name__ == "__main__":
    all_media = []
    
    # URLs to scrape
    urls_to_scrape = [
        "https://ppl.madhesh.gov.np/photo-gallery",
        "https://ppl.madhesh.gov.np",  # Homepage for sliders and logos
        "https://ppl.madhesh.gov.np/staff"  # Staff page for employee photos
    ]
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    for url in urls_to_scrape:
        try:
            print(f"Scraping media from {url}...")
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            if 'photo-gallery' in url:
                media_items = scrape_media_from_gallery(response.text)
            elif 'staff' in url:
                media_items = scrape_staff_media(response.text)
            else:
                media_items = scrape_homepage_media(response.text)
            
            all_media.extend(media_items)
            print(f"Found {len(media_items)} media items from {url}")
            
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            continue
    
    # Remove duplicates based on URL
    unique_media = []
    seen_urls = set()
    
    for media in all_media:
        if media['url'] not in seen_urls:
            unique_media.append(media)
            seen_urls.add(media['url'])
    
    print(f"\nTotal unique media items extracted: {len(unique_media)}")
    
    # Print summary
    folders = {}
    for media in unique_media:
        folder = media['folder']
        folders[folder] = folders.get(folder, 0) + 1
    
    print("\nMedia distribution by folder:")
    for folder, count in folders.items():
        print(f"- {folder}: {count} items")
    
    # Save to JSON
    save_media_to_json(unique_media)
    
    # Generate SQL
    sql_statements = generate_media_sql_insert(unique_media)
    
    # Save SQL to file
    with open('insert_media.sql', 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(sql_statements))
    
    print(f"\nSQL INSERT statements saved to insert_media.sql")
    
    # Print first few items as preview
    print("\nPreview of first 3 media items:")
    for i, media in enumerate(unique_media[:3]):
        print(f"{i+1}. {media['title']} ({media['folder']}) - {media['url']}")