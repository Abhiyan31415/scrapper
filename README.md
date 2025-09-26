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

## 📋 Comprehensive File Documentation

### **Python Scripts**

#### `employees_media/media_scraper.py`
**Primary Function**: Main orchestrator for all media content scraping
- **What it does**: 
  - Scrapes homepage sliders, gallery images, logos, and employee photos
  - Implements systematic file naming with timestamp-hash-description pattern
  - Handles multiple image sources and formats (jpg, png, gif, webp)
  - Integrates with Backblaze B2 cloud storage for URL generation
  - Generates PostgreSQL INSERT statements with proper JSONB formatting
- **Key Features**:
  - Multi-threaded downloading for performance
  - Error handling with retry logic
  - Duplicate detection and prevention
  - File size validation and metadata extraction
  - Category-based organization (employees/, gallery/, sliders/, logos/, misc/)
- **Output Files**:
  - Downloaded images in `assets_employees_media/`
  - `insert_media_b2_updated.sql` with media records
- **Dependencies**: BeautifulSoup4, requests, pathlib, hashlib

#### `employees_media/download_employee_photos.py`
**Primary Function**: Specialized employee photo extraction and management
- **What it does**:
  - Targets employee profile pages for photo extraction
  - Maps photos to employee database records via photoMediaId
  - Handles staff directory pages with pagination
  - Processes employee name-photo correlations
- **Key Features**:
  - Employee ID to photo mapping
  - Name-based photo identification
  - Profile page parsing with fallback mechanisms
  - Database relationship maintenance
- **Output Files**:
  - Employee photos with systematic naming
  - `update_employee_photos.sql` for photoMediaId mapping
- **Dependencies**: BeautifulSoup4, requests, re (regex)

#### `employees_media/reorganize_and_update.py`
**Primary Function**: File organization and database synchronization utility
- **What it does**:
  - Reorganizes downloaded files into proper directory structure
  - Updates database records to reflect new file locations
  - Validates file integrity after reorganization
  - Synchronizes file paths between filesystem and database
- **Key Features**:
  - Batch file moving with progress tracking
  - Database path updates with transaction safety
  - Broken link detection and cleanup
  - Duplicate file resolution
- **Output Files**:
  - Reorganized file structure
  - Updated SQL statements for path corrections
- **Dependencies**: os, shutil, pathlib

#### `employees_media/image_downloader.py`
**Primary Function**: Generic image downloading utility with robust error handling
- **What it does**:
  - Downloads images from URLs with retry logic
  - Validates image formats and file integrity
  - Handles various HTTP response codes and redirects
  - Implements rate limiting to respect server resources
- **Key Features**:
  - Exponential backoff retry mechanism
  - MIME type validation
  - Progress tracking with tqdm
  - Memory-efficient streaming downloads
  - Custom headers for legitimate scraping
- **Output Files**:
  - Downloaded image files
  - Download log files
- **Dependencies**: requests, tqdm, mimetypes

#### `employees_media/rename_employees.py`
**Primary Function**: Batch renaming tool for systematic file organization
- **What it does**:
  - Renames files to follow project naming conventions
  - Updates database records with new filenames
  - Maintains file extension and metadata
  - Handles special characters in Nepali filenames
- **Key Features**:
  - Pattern-based renaming with timestamp-hash system
  - Database synchronization during rename operations
  - Rollback capability for failed operations
  - Unicode filename support for Nepali text
- **Output Files**:
  - Renamed files following project conventions
  - Updated SQL statements with new filenames
- **Dependencies**: os, re, unicodedata

#### `documents_scrapper/pdf_publications_scraper.py`
**Primary Function**: Comprehensive PDF document extraction and processing
- **What it does**:
  - Scrapes PDF publications from /publications page
  - Downloads actual files and calculates real file sizes
  - Handles URL-encoded Nepali filenames properly
  - Extracts document metadata (title, description, date)
  - Generates complete database records for documents table
- **Key Features**:
  - Multi-method PDF container detection
  - URL decoding for non-ASCII filenames
  - Actual file size calculation (not estimated)
  - Document categorization and tagging
  - Publication date extraction from content
- **Output Files**:
  - Downloaded PDFs in `documents/` folder
  - `insert_publications.sql` with document records
  - `update_queries.sql` for title corrections
- **Dependencies**: BeautifulSoup4, requests, urllib.parse, pathlib

#### `documents_scrapper/update_document_names.py`
**Primary Function**: Document title and metadata updater
- **What it does**:
  - Updates document titles from generic "Document X" to actual filenames
  - Handles Nepali text encoding in database updates
  - Generates UPDATE queries for existing records
  - Maintains document metadata consistency
- **Key Features**:
  - JSONB field updates for multilingual titles
  - Batch update operations for performance
  - Unicode text handling for Nepali content
  - Database transaction safety
- **Output Files**:
  - `update_queries.sql` with title update statements
- **Dependencies**: json, pathlib

### **SQL Files**

#### `employees_media/departments.sql`
**Primary Function**: Department table creation and data insertion
- **What it contains**:
  - CREATE TABLE statement for departments with proper schema
  - INSERT statements for all PPL Madhesh departments
  - JSONB fields for bilingual department names (English/Nepali)
  - Foreign key constraints and indexing
- **Schema Features**:
  - UUID primary keys for departments
  - NOT NULL constraints on essential fields
  - JSONB columns for multilingual support
  - Proper timestamp fields (createdAt, updatedAt)

#### `employees_media/insert_employees_updated.sql`
**Primary Function**: Complete employee records insertion
- **What it contains**:
  - INSERT statements for all scraped employees
  - Employee personal information with bilingual names
  - Department associations via foreign keys
  - Contact information and job titles
  - photoMediaId mappings to media table
- **Key Features**:
  - JSONB formatting for names and titles
  - Department relationship maintenance
  - Contact information validation
  - Proper NULL handling for missing data

#### `employees_media/insert_media_b2_updated.sql`
**Primary Function**: Media files records with Backblaze B2 integration
- **What it contains**:
  - INSERT statements for all downloaded media files
  - Backblaze B2 cloud storage URLs
  - File metadata (size, type, dimensions)
  - Category-based organization records
  - Original filename preservation
- **Key Features**:
  - B2 bucket URL formatting
  - File size and type validation
  - Category assignment (employees, gallery, sliders, etc.)
  - Metadata extraction and storage

#### `employees_media/update_employee_photos.sql`
**Primary Function**: Employee-photo relationship updates
- **What it contains**:
  - UPDATE statements linking employees to their photos
  - photoMediaId assignments for proper relationships
  - Photo verification and validation updates
- **Key Features**:
  - Foreign key relationship updates
  - Photo existence validation
  - Batch update operations for performance

#### `documents_scrapper/update_queries.sql`
**Primary Function**: Document title and metadata corrections
- **What it contains**:
  - UPDATE statements changing titles from "Document X" to actual names
  - Nepali filename handling in JSONB fields
  - Document metadata corrections
  - Timestamp updates for modification tracking
- **Key Features**:
  - Unicode text handling for Nepali content
  - JSONB field updates with proper escaping
  - Bulk update operations
  - Transaction safety measures

### **Configuration and Support Files**

#### `requirements.txt`
**Primary Function**: Python dependency management
- **What it contains**:
  - All required Python packages with specific versions
  - Organized by functionality (web scraping, storage, utilities)
  - Development and runtime dependencies
- **Categories**:
  - Web scraping: beautifulsoup4, requests, soupsieve
  - Cloud storage: b2, b2sdk
  - Utilities: tqdm, tabulate, arrow
  - Type hints: typing_extensions, annotated-types

#### `.gitignore`
**Primary Function**: Version control exclusions
- **What it excludes**:
  - Virtual environment files (`myvenv/`)
  - Downloaded media and documents
  - Cache and temporary files
  - Environment variables and secrets
  - IDE-specific files

#### `myvenv/`
**Primary Function**: Python virtual environment
- **What it contains**:
  - Isolated Python installation
  - All project dependencies
  - Python executables and scripts
  - Package installations and configurations

### **Storage Directories**

#### `assets_employees_media/`
**Primary Function**: Downloaded media files storage
- **Organization**:
  - `employees/`: Employee profile photos
  - `gallery/`: Website gallery images  
  - `sliders/`: Homepage slider images
  - `logos/`: Organization logos and branding
  - `misc/`: Other miscellaneous images
- **File Naming**: `{timestamp}-{hash}-{description}.{ext}`

#### `documents/`
**Primary Function**: PDF publications storage
- **Organization**:
  - All PDFs with systematic naming
  - Original Nepali filenames preserved in database
  - File sizes accurately calculated
- **File Types**: Government documents, forms, policies, reports

### **Legacy and Utility Files**

#### `employees_media/scapper.py` (Deprecated)
**Primary Function**: Original scraping script (no longer used)
- **Status**: Legacy code maintained for reference
- **Replaced by**: `media_scraper.py` with enhanced functionality
- **Note**: Contains original scraping logic before optimization

## 🔄 File Interaction Flow

### Data Processing Pipeline:
1. **Scraping Phase**: `media_scraper.py` + `pdf_publications_scraper.py`
2. **Organization Phase**: `reorganize_and_update.py` + `rename_employees.py`
3. **Database Phase**: SQL files executed in sequence
4. **Verification Phase**: `update_document_names.py` + photo mapping scripts

### Database Relationship Flow:
1. **departments.sql** → Creates department structure
2. **insert_employees_updated.sql** → Adds employees with dept references
3. **insert_media_b2_updated.sql** → Creates media records
4. **update_employee_photos.sql** → Links employees to photos
5. **update_queries.sql** → Finalizes document metadata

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