import re
from bs4 import BeautifulSoup
from datetime import datetime
import json
import requests

def scrape_employee_data(html_content):
    """
    Scrape employee data from HTML table and map to database schema
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Find the table
    table = soup.find('table', {'id': 'draggableviews-table-karamacaarai-vaivarana-page-1'})
    
    employees = []
    
    if table:
        # Find all data rows (skip header)
        rows = table.find('tbody').find_all('tr', class_='draggable')
        
        for index, row in enumerate(rows):
            cells = row.find_all('td')
            
            if len(cells) >= 5:  # Ensure we have enough columns
                # Extract data from each cell
                name = cells[0].get_text().strip()
                position = cells[1].get_text().strip()
                mobile_number = cells[2].get_text().strip()
                email = cells[3].get_text().strip()
                
                # Extract photo URL if available
                photo_cell = cells[4]
                photo_url = None
                img_tag = photo_cell.find('img')
                if img_tag and img_tag.get('src'):
                    photo_url = img_tag.get('src')
                    # Convert relative URL to absolute if needed
                    if photo_url.startswith('/'):
                        photo_url = 'https://ppl.madhesh.gov.np' + photo_url
                
                # Clean mobile number (remove extra characters)
                mobile_clean = re.sub(r'[^\d+]', '', mobile_number) if mobile_number else None
                
                # Map to database schema
                employee_data = {
                    'id': None,  # Auto-generated
                    'name': name if name else None,
                    'departmentId': None,  # Need to determine department mapping
                    'position': position if position else None,
                    'order': index + 1,  # Use table order
                    'mobileNumber': mobile_clean if mobile_clean else None,
                    'telephone': None,  # Not available in source
                    'email': email if email and email != 'pplsiraha@gmail.com' else None,  # Filter generic email
                    'roomNumber': None,  # Not available in source
                    'photoMediaId': None,  # Would need to process photo URL
                    'photoUrl': photo_url,  # Additional field for reference
                    'isActive': True,  # Assume active since they're listed
                    'createdAt': datetime.now().isoformat(),
                    'updatedAt': datetime.now().isoformat(),
                    'showUpInHomepage': False,  # Default value
                    'showDownInHomepage': False  # Default value
                }
                
                employees.append(employee_data)
    
    return employees

def save_to_json(employees, filename='employees.json'):
    """Save employee data to JSON file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(employees, f, ensure_ascii=False, indent=2)
    print(f"Data saved to {filename}")

def generate_sql_insert(employees):
    """Generate SQL INSERT statements"""
    sql_statements = []
    
    for emp in employees:
        values = []
        values.append(f"'{emp['name']}'" if emp['name'] else 'NULL')
        values.append('NULL')  # departmentId
        values.append(f"'{emp['position']}'" if emp['position'] else 'NULL')
        values.append(str(emp['order']))
        values.append(f"'{emp['mobileNumber']}'" if emp['mobileNumber'] else 'NULL')
        values.append('NULL')  # telephone
        values.append(f"'{emp['email']}'" if emp['email'] else 'NULL')
        values.append('NULL')  # roomNumber
        values.append('NULL')  # photoMediaId
        values.append(str(emp['isActive']).lower())
        values.append(f"'{emp['createdAt']}'")
        values.append(f"'{emp['updatedAt']}'")
        values.append(str(emp['showUpInHomepage']).lower())
        values.append(str(emp['showDownInHomepage']).lower())
        
        sql = f"""INSERT INTO employees (name, departmentId, position, "order", mobileNumber, telephone, email, roomNumber, photoMediaId, isActive, createdAt, updatedAt, showUpInHomepage, showDownInHomepage) 
VALUES ({', '.join(values)});"""
        
        sql_statements.append(sql)
    
    return sql_statements

# Main execution
if __name__ == "__main__":
    # URL to scrape
    url = "https://ppl.madhesh.gov.np/staff"
    
    try:
        # Fetch HTML content from the URL
        print(f"Fetching data from {url}...")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        html_content = response.text
        print("Successfully fetched HTML content")
        
    except requests.RequestException as e:
        print(f"Error fetching URL: {e}")
        print("Falling back to manual HTML content...")
        html_content = """
        <!-- Paste your HTML table here if the URL fetch fails -->
        """
    
    # If reading from file
    # with open('table.html', 'r', encoding='utf-8') as f:
    #     html_content = f.read()
    
    employees = scrape_employee_data(html_content)
    
    # Print extracted data
    print(f"Extracted {len(employees)} employees:")
    for emp in employees:
        print(f"- {emp['name']} ({emp['position']}) - {emp['mobileNumber']}")
    
    # Save to JSON
    save_to_json(employees)
    
    # Generate SQL
    sql_statements = generate_sql_insert(employees)
    
    # Save SQL to file
    with open('insert_employees.sql', 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(sql_statements))
    
    print("\nSQL INSERT statements saved to insert_employees.sql")