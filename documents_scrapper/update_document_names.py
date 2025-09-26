#!/usr/bin/env python3

import re

def update_original_names_to_document_numbers():
    """Update originalName fields to use document_number format"""
    
    # Read the SQL file
    with open('insert_publications.sql', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all INSERT statements and update originalName
    pattern = r"VALUES \('([^']+)',\s*\n\s*'([^']+)'::jsonb,\s*\n\s*'([^']+)'::jsonb,\s*\n\s*'([^']+)',\s*\n\s*'([^']+)',\s*\n"
    
    def replace_original_name(match):
        doc_id = match.group(1)
        title_json = match.group(2)
        description_json = match.group(3)
        filename = match.group(4)
        original_name = match.group(5)
        
        # Extract document number from the filename or generate one
        # Look for document number in filename
        doc_num_match = re.search(r'document_(\d+)', filename)
        if doc_num_match:
            doc_number = f"DOC-{doc_num_match.group(1).zfill(3)}.pdf"
        else:
            # Generate document number based on position or other logic
            # For now, extract from the filename pattern
            timestamp_match = re.search(r'(\d+)-', filename)
            if timestamp_match:
                # Use last 3 digits of timestamp as doc number
                last_digits = timestamp_match.group(1)[-3:]
                doc_number = f"DOC-{last_digits}.pdf"
            else:
                doc_number = f"DOC-{original_name[:3].upper()}.pdf"
        
        return f"VALUES ('{doc_id}', \n        '{title_json}'::jsonb, \n        '{description_json}'::jsonb, \n        '{filename}', \n        '{doc_number}', \n"
    
    # Apply the replacement
    updated_content = re.sub(pattern, replace_original_name, content)
    
    # Write back the updated content
    with open('insert_publications_updated.sql', 'w', encoding='utf-8') as f:
        f.write(updated_content)
    
    print(" Updated originalName fields to document number format")
    print(" Updated file saved as: insert_publications_updated.sql")

if __name__ == "__main__":
    update_original_names_to_document_numbers()