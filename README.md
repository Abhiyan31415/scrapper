# PPL Madhesh Website Scraper & Database Management System

A comprehensive web scraping and database management system for extracting and organizing content from the PPL Madhesh government website (https://ppl.madhesh.gov.np). This project includes scrapers for employees, media content, and PDF publications, along with SQL generation for PostgreSQL database integration.

## Project Structure

```
B2/
├── employees_media/           # Employee and media scraping modules
│   ├── media_scraper.py      # Main media content scraper
│   ├── download_employee_photos.py  # Employee photo downloader
│   ├── reorganize_and_update.py     # File organization utility
│   ├── scapper.py            # Legacy scraper (deprecated)
│   ├── image_downloader.py   # Generic image download utility
│   ├── rename_employees.py   # Employee photo renaming tool
│   ├── departments.sql       # Department table SQL
│   ├── insert_employees_updated.sql  # Employee records SQL
│   ├── insert_media_b2_updated.sql   # Media records with B2 URLs
│   └── update_employee_photos.sql    # Photo mapping updates
├── documents_scrapper/       # PDF publications scraping
│   ├── pdf_publications_scraper.py  # PDF scraper and downloader
│   ├── update_document_names.py     # Document name updater
│   ├── update_queries.sql    # Document title update queries
│   └── insert_employees_updated.sql # Employee data backup
├── documents/               # Downloaded PDF files storage
├── assets_employees_media/  # Downloaded media files storage
├── myvenv/                 # Python virtual environment
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

##  Features

### 1. **Employee Data Management**
- Scrapes employee information from PPL website
- Downloads and organizes employee photos
- Generates PostgreSQL-compatible SQL INSERT statements
- Maps photos to employee records with proper file naming

### 2. **Media Content Scraping**
- Extracts images from multiple website sections (gallery, sliders, logos)
- Systematic file naming with timestamp-hash-description pattern
- Backblaze B2 cloud storage integration
- Proper categorization (employees, gallery, sliders, logos, misc)

### 3. **PDF Publications Processing**
- Scrapes PDF documents from /publications page
- Downloads files with actual size verification
- Handles URL-encoded Nepali filenames
- Generates proper metadata for database storage

### 4. **Database Integration**
- PostgreSQL schema compliance with NOT NULL constraints
- JSONB field formatting for multilingual content
- Foreign key relationships between tables
- UPDATE and INSERT query generation

##  Installation & Setup

### Prerequisites
- Python 3.12+
- PostgreSQL database
- Backblaze B2 account (optional, for cloud storage)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd B2

# Create and activate virtual environment
python -m venv myvenv
source myvenv/bin/activate  # Linux/Mac
# or
myvenv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Environment Setup
Create a `.env` file for Backblaze B2 configuration (if using cloud storage):
```bash
B2_APPLICATION_KEY_ID=your_key_id
B2_APPLICATION_KEY=your_application_key
B2_BUCKET_NAME=your_bucket_name
```

## 📋 Usage Guide

### 1. Employee Data Scraping
```bash
# Scrape employee data and photos
cd employees_media
python media_scraper.py

# Download employee photos specifically
python download_employee_photos.py

# Rename and reorganize files
python rename_employees.py
python reorganize_and_update.py
```

### 2. PDF Publications Scraping
```bash
# Scrape and download PDF publications
cd documents_scrapper
python pdf_publications_scraper.py

# Update document names in database
python update_document_names.py
```

### 3. Database Operations
```bash
# Run SQL files in PostgreSQL in this order:
# 1. Create departments
psql -d your_database -f employees_media/departments.sql

# 2. Insert employee records
psql -d your_database -f employees_media/insert_employees_updated.sql

# 3. Insert media records
psql -d your_database -f employees_media/insert_media_b2_updated.sql

# 4. Update employee photos mapping
psql -d your_database -f employees_media/update_employee_photos.sql

# 5. Update document titles
psql -d your_database -f documents_scrapper/update_queries.sql
```

## 🗃️ Database Schema

### Tables Structure
- **departments**: Department information with JSONB titles
- **employees**: Employee records with multilingual names and details
- **media**: Media files with B2 cloud URLs and metadata
- **documents**: PDF publications with proper categorization

### Key Features
- JSONB fields for English/Nepali bilingual content
- NOT NULL constraints for data integrity
- Foreign key relationships for referential integrity
- Proper indexing for performance

## 📁 File Naming Conventions

### Media Files
```
{timestamp}-{hash}-{description}.{extension}
Example: 1758869441681-2hwusde7dat0-employee_photo.jpg
```

### Categories
- `employees/`: Employee photos
- `gallery/`: Website gallery images
- `sliders/`: Homepage slider images
- `logos/`: Organization logos
- `misc/`: Miscellaneous images
- `documents/`: PDF publications

## 🔧 Key Scripts Explained

### `media_scraper.py`
- **Purpose**: Main scraper for all website media content
- **Features**: Multi-section scraping, systematic naming, B2 integration
- **Output**: Downloaded files + SQL INSERT statements

### `pdf_publications_scraper.py`
- **Purpose**: PDF document scraper with download capability
- **Features**: Multi-method container detection, actual file sizes, Nepali filename support
- **Output**: Downloaded PDFs + metadata SQL

### `download_employee_photos.py`
- **Purpose**: Specialized employee photo downloader
- **Features**: Staff photo detection, proper naming, database mapping
- **Output**: Employee photos + photoMediaId mappings

### `rename_employees.py`
- **Purpose**: Batch renaming tool for employee files
- **Features**: Systematic renaming, database ID correlation
- **Output**: Renamed files + updated SQL

## 🌐 Supported Website Sections

### Employee Data
- Staff listing pages
- Employee profile photos
- Department information
- Contact details

### Media Content
- Homepage sliders
- Photo galleries  
- Organization logos
- Miscellaneous images

### Publications
- PDF documents from /publications
- Government forms and reports
- Policy documents
- Public notices

##  Error Handling

### Common Issues & Solutions

1. **Network Timeouts**
   - Solution: Implemented retry logic with exponential backoff
   - Location: All scraper files have timeout handling

2. **URL-Encoded Filenames**
   - Solution: Proper URL decoding for Nepali text
   - Location: `pdf_publications_scraper.py`

3. **Missing Images**
   - Solution: Error logging and continued processing
   - Location: Download functions in all scrapers

4. **Database Constraint Violations**
   - Solution: JSONB validation and NOT NULL handling
   - Location: All SQL generation functions

##  Performance Metrics

### Scraping Results
- **Employees**: ~50+ employee records processed
- **Media Files**: 500+ images organized across categories
- **PDF Documents**: 10+ publications with full metadata
- **File Sizes**: Properly calculated (852KB - 13MB range)

### Processing Time
- Employee scraping: ~2-3 minutes
- Media download: ~5-10 minutes (depending on file sizes)
- PDF processing: ~1-2 minutes

## Security Considerations

### Data Privacy
- No sensitive employee data scraped beyond public profiles
- URL validation to prevent directory traversal
- Proper file type validation

### Rate Limiting
- Respectful scraping with delays between requests
- Error handling for rate limiting responses
- Exponential backoff on failures

## Testing

### Manual Testing
```bash
# Test individual components
python -c "from media_scraper import test_connection; test_connection()"

# Validate SQL syntax
psql -d test_db --dry-run -f employees_media/departments.sql
```

### File Validation
```bash
# Check downloaded files
ls -la assets_employees_media/
ls -la documents/

# Verify file sizes match SQL records
wc -c documents/*.pdf
```

## Future Enhancements

### Planned Features
1. **Automated Scheduling**: Cron job integration for regular updates
2. **API Integration**: REST API for real-time data access
3. **Image Processing**: Thumbnail generation and optimization
4. **Backup System**: Automated database and file backups
5. **Monitoring**: Health checks and performance monitoring

### Technical Improvements
1. **Async Processing**: Concurrent downloads for better performance  
2. **Docker Support**: Containerization for easy deployment
3. **Configuration Management**: YAML-based configuration files
4. **Logging Enhancement**: Structured logging with different levels

## Contributing

### Development Setup
1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Follow existing code style and naming conventions
4. Test thoroughly before submitting PR
5. Update documentation as needed

### Code Style
- Python: Follow PEP 8 guidelines
- SQL: Use uppercase keywords, proper indentation
- Comments: Explain complex logic and business rules

## License

This project is developed for government data management purposes. Please ensure compliance with local data protection regulations when using or modifying this code.

## Support

For issues, questions, or contributions:
1. Check existing documentation
2. Review error logs in terminal output
3. Validate database schema compatibility
4. Test with minimal dataset first

---

**Last Updated**: September 26, 2025  
**Version**: 1.0.0  
**Compatibility**: Python 3.12+, PostgreSQL 12+