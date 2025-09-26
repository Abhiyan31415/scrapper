#!/usr/bin/env python3

import requests
from bs4 import BeautifulSoup
import os
import json
import hashlib
import random
import string
from datetime import datetime
from urllib.parse import urljoin, urlparse
import mimetypes
from pathlib import Path

def generate_random_hash(length=12):
    """Generate random hash for filename"""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_timestamp():
    """Generate timestamp like pattern"""
    return int(datetime.now().timestamp() * 1000)

def generate_document_id():
    """Generate document ID similar to the pattern"""
    chars = string.ascii_lowercase + string.digits
    return 'cmf' + ''.join(random.choice(chars) for _ in range(20))

def clean_filename(filename):
    """Clean filename for safe file system usage"""
    # Remove or replace problematic characters
    filename = filename.replace('/', '_').replace('\\', '_')
    filename = filename.replace(':', '_').replace('*', '_')
    filename = filename.replace('?', '_').replace('"', '_')
    filename = filename.replace('<', '_').replace('>', '_')
    filename = filename.replace('|', '_')
    return filename

def extract_nepali_date_year(text):
    """Extract Nepali year from text"""
    import re
    # Look for patterns like २०७५, २०७७, etc.
    nepali_year_pattern = r'२०[७-९]\d'
    match = re.search(nepali_year_pattern, text)
    if match:
        nepali_year = match.group()
        # Convert Nepali digits to English
        nepali_to_english = {'०': '0', '१': '1', '२': '2', '३': '3', '४': '4', 
                           '५': '5', '६': '6', '७': '7', '८': '8', '९': '9'}
        english_year = ''.join(nepali_to_english.get(char, char) for char in nepali_year)
        return int(english_year)
    return None

def scrape_publications():
    """Scrape publications from the website and download PDFs"""
    
    url = "https://ppl.madhesh.gov.np/publications"
    
    print(f"🔍 Scraping publications from: {url}")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Create documents directory
        documents_dir = Path('documents')
        documents_dir.mkdir(exist_ok=True)
        
        # Look for publication containers - try multiple approaches
        publications = []
        
        # Method 1: Look for all PDF links directly
        pdf_links = soup.find_all('a', href=lambda href: href and '.pdf' in href.lower())
        
        print(f"📄 Found {len(pdf_links)} direct PDF links")
        
        # Method 2: Look for containers that might hold PDF info
        publication_containers = soup.find_all(['div', 'tr', 'li', 'article'], class_=lambda x: x and any(
            term in x.lower() for term in ['publication', 'document', 'file', 'pdf', 'row', 'item', 'card']
        ))
        
        # Method 3: Look for any elements containing PDF links
        elements_with_pdfs = soup.find_all(lambda tag: tag.find('a', href=lambda href: href and '.pdf' in href.lower()))
        
        # Combine all approaches
        all_containers = set()
        
        # Add direct PDF links as containers
        for link in pdf_links:
            all_containers.add(link)
        
        # Add publication containers that have PDF links
        for container in publication_containers:
            if container.find('a', href=lambda href: href and '.pdf' in href.lower()):
                all_containers.add(container)
        
        # Add other elements with PDFs
        for elem in elements_with_pdfs:
            all_containers.add(elem)
        
        print(f"📄 Total containers to process: {len(all_containers)}")
        
        processed_urls = set()  # Avoid duplicates
        
        for i, container in enumerate(all_containers, 1):
            try:
                # Find PDF link within container
                if container.name == 'a' and container.get('href') and '.pdf' in container.get('href').lower():
                    # Container is the PDF link itself
                    pdf_link = container
                else:
                    # Look for PDF link within container
                    pdf_link = container.find('a', href=lambda href: href and '.pdf' in href.lower())
                
                if not pdf_link:
                    continue
                
                pdf_url = pdf_link.get('href')
                if not pdf_url or pdf_url in processed_urls:
                    continue
                
                processed_urls.add(pdf_url)
                
                # Make absolute URL
                if not pdf_url.startswith('http'):
                    pdf_url = urljoin(url, pdf_url)
                
                # Extract title - look for title in various places
                title_en = ""
                
                # Try to get title from link text
                link_text = pdf_link.get_text(strip=True)
                if link_text and not link_text.lower() in ['download', 'pdf', 'view']:
                    title_en = link_text
                
                # If no good title from link, look in container
                if not title_en or len(title_en) < 10:
                    # Look for headings
                    heading = container.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
                    if heading:
                        title_en = heading.get_text(strip=True)
                    else:
                        # Look for title attribute or data-title
                        title_attr = pdf_link.get('title') or pdf_link.get('data-title')
                        if title_attr:
                            title_en = title_attr
                        else:
                            # Look for nearby text elements
                            text_elements = container.find_all(['p', 'span', 'div'], string=True)
                            for elem in text_elements:
                                text = elem.get_text(strip=True)
                                if text and len(text) > 10 and not text.lower() in ['download', 'pdf', 'view', 'file']:
                                    title_en = text
                                    break
                
                # Get original filename from URL
                original_name = os.path.basename(urlparse(pdf_url).path)
                
                # Clean up original name if URL encoded
                if '%' in original_name:
                    try:
                        from urllib.parse import unquote
                        original_name = unquote(original_name)
                    except:
                        pass
                
                # Clean up title
                title_en = title_en.replace('\n', ' ').replace('\t', ' ').strip()
                if len(title_en) > 200:
                    title_en = title_en[:200] + "..."
                
                if not title_en or title_en.lower() in ['download', 'pdf', 'file']:
                    title_en = f"Document {i}"
                
                print(f"� [{i}] Downloading: {title_en[:60]}...")
                print(f"    Original: {original_name}")
                print(f"    URL: {pdf_url[:80]}...")
                
                # Download the PDF
                try:
                    pdf_response = requests.get(pdf_url, headers=headers, timeout=60)
                    pdf_response.raise_for_status()
                    
                    # Generate metadata with actual file size
                    timestamp = generate_timestamp()
                    random_hash = generate_random_hash()
                    clean_title = clean_filename(title_en.lower().replace(' ', '_'))[:30]
                    new_filename = f"{timestamp}-{random_hash}-{clean_title}.pdf"
                    
                    # Save file
                    file_path = documents_dir / new_filename
                    with open(file_path, 'wb') as f:
                        f.write(pdf_response.content)
                    
                    file_size = len(pdf_response.content)
                    print(f"✅ Downloaded: {new_filename} ({file_size} bytes)")
                    
                except Exception as download_error:
                    print(f"❌ Failed to download {pdf_url}: {str(download_error)}")
                    file_size = 0  # Set to 0 if download failed
                    # Still generate filename for database consistency
                    timestamp = generate_timestamp()
                    random_hash = generate_random_hash()
                    clean_title = clean_filename(title_en.lower().replace(' ', '_'))[:30]
                    new_filename = f"{timestamp}-{random_hash}-{clean_title}.pdf"
                
                # Determine category based on content
                category = "OTHER"
                document_type = "PDF"
                
                title_lower = title_en.lower()
                original_lower = original_name.lower()
                
                if any(word in title_lower + ' ' + original_lower for word in ['notice', 'सुचना', 'सूचना']):
                    category = "NOTICE"
                elif any(word in title_lower + ' ' + original_lower for word in ['form', 'फारम', 'आवेदन']):
                    category = "FORM"
                elif any(word in title_lower + ' ' + original_lower for word in ['directive', 'निर्देशिका', 'guideline']):
                    category = "OFFICIAL"
                elif any(word in title_lower + ' ' + original_lower for word in ['report', 'प्रतिवेदन']):
                    category = "REPORT"
                elif any(word in title_lower + ' ' + original_lower for word in ['diary', 'डायरी']):
                    category = "PUBLICATION"
                
                # Extract year for publish date
                nepali_year = extract_nepali_date_year(title_en + ' ' + original_name)
                publish_date = None
                if nepali_year:
                    # Convert Nepali year to approximate Gregorian date
                    gregorian_year = nepali_year - 57
                    publish_date = f"{gregorian_year}-01-01 18:15:00"
                
                # Generate tags
                tags = []
                combined_text = title_lower + ' ' + original_lower
                if 'notice' in combined_text or 'सुचना' in title_en + original_name:
                    tags.append('notice')
                if 'form' in combined_text or 'फारम' in title_en + original_name:
                    tags.append('form')
                if 'report' in combined_text or 'प्रतिवेदन' in title_en + original_name:
                    tags.append('report')
                if 'diary' in combined_text or 'डायरी' in title_en + original_name:
                    tags.append('diary')
                
                publication = {
                    'id': generate_document_id(),
                    'title_en': title_en,
                    'title_ne': '',  # Would need translation or extraction
                    'description_en': '',
                    'description_ne': '',
                    'fileName': new_filename,
                    'originalName': original_name,  # Keep the actual scraped filename
                    'filePath': f"documents/{new_filename}",
                    'fileSize': file_size,  # Now contains actual downloaded file size
                    'mimeType': 'application/pdf',
                    'documentType': document_type,
                    'category': category,
                    'status': 'PUBLISHED',
                    'documentNumber': '',
                    'version': '1.0',
                    'publishDate': publish_date,
                    'expiryDate': None,
                    'tags': tags,
                    'isPublic': True,
                    'url': pdf_url
                }
                
                publications.append(publication)
                
            except Exception as e:
                print(f"❌ Failed to process container {i}: {str(e)}")
                continue
        
        # Save metadata
        with open('publications_metadata_updated.json', 'w', encoding='utf-8') as f:
            json.dump(publications, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"\n📊 Summary:")
        print(f"✅ Successfully downloaded: {len(publications)} publications")
        print(f"📁 Files saved in: {documents_dir.absolute()}")
        print(f"📋 Metadata saved in: publications_metadata_updated.json")
        
        return publications
        
    except Exception as e:
        print(f"❌ Error scraping publications: {str(e)}")
        return []

def generate_sql_inserts(publications):
    """Generate SQL INSERT statements for the publications"""
    
    sql_statements = []
    
    sql_statements.append("-- Insert publications into database")
    sql_statements.append("-- Generated from scraped PDF documents\n")
    
    for i, pub in enumerate(publications, 1):
        title_json = json.dumps({"en": pub['title_en'], "ne": pub['title_ne']}, ensure_ascii=False)
        description_json = json.dumps({"en": pub['description_en'], "ne": pub['description_ne']}, ensure_ascii=False)
        
        tags_array = '{' + ','.join(f'"{tag}"' for tag in pub['tags']) + '}' if pub['tags'] else '{}'
        
        publish_date_sql = f"'{pub['publishDate']}'" if pub['publishDate'] else 'NULL'
        expiry_date_sql = f"'{pub['expiryDate']}'" if pub['expiryDate'] else 'NULL'
        
        sql = f"""INSERT INTO documents ("id", "title", "description", "fileName", "originalName", "filePath", "fileSize", "mimeType", "documentType", "category", "status", "documentNumber", "version", "publishDate", "expiryDate", "tags", "isPublic", "createdAt", "updatedAt") 
VALUES ('{pub['id']}', 
        '{title_json}'::jsonb, 
        '{description_json}'::jsonb, 
        '{pub['fileName']}', 
        '{pub['originalName']}', 
        '{pub['filePath']}', 
        {pub['fileSize']}, 
        '{pub['mimeType']}', 
        '{pub['documentType']}', 
        '{pub['category']}', 
        '{pub['status']}', 
        '', 
        '{pub['version']}', 
        {publish_date_sql}, 
        {expiry_date_sql}, 
        '{tags_array}', 
        {str(pub['isPublic']).lower()}, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);"""
        
        sql_statements.append(sql)
        sql_statements.append("")  # Empty line for readability
    
    return '\n'.join(sql_statements)

def main():
    """Main function"""
    print("🚀 Starting PDF Publications Scraper")
    print("=" * 50)
    
    publications = scrape_publications()
    
    if publications:
        print("\n📝 Generating SQL INSERT statements...")
        sql_content = generate_sql_inserts(publications)
        
        with open('insert_publications.sql', 'w', encoding='utf-8') as f:
            f.write(sql_content)
        
        print(f"✅ SQL file created: insert_publications.sql")
        
        # Show sample of what was found
        print(f"\n📋 Sample Publications Found:")
        for i, pub in enumerate(publications[:3], 1):
            print(f"{i}. {pub['title_en'][:60]}...")
            print(f"   File: {pub['fileName']}")
            print(f"   Size: {pub['fileSize']} bytes")
            print(f"   Category: {pub['category']}")
            print()
    
    else:
        print("❌ No publications were found or processed.")

if __name__ == "__main__":
    main()