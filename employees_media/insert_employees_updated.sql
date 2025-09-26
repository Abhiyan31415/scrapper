-- Insert employees with proper NOT NULL constraints satisfied and department assignments
-- Based on employees table schema with all required fields properly formatted

-- Employee 1: Mohan Mahatto - Crop Protection Officer (assign to Agriculture Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_mohan_001', 
        '{"en": "Mohan Mahatto", "ne": "मोहन महत्तो"}', 
        'dept_agriculture_002', 
        '{"en": "Crop Protection Officer (8th)", "ne": "बाली संरक्षण अधिकृत (आठौं)"}', 
        1, 
        '9845854007', 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4w', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 2: Baldev Thakur - Agricultural Extension Officer (assign to Agriculture Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_baldev_002', 
        '{"en": "Baldev Thakur", "ne": "बलदेव ठाकुर"}', 
        'dept_agriculture_002', 
        '{"en": "Agricultural Extension Officer (7th)", "ne": "कृषि प्रसार अधिकृत (अधिकृतस्तर सातौँ)"}', 
        2, 
        '9847850759', 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4p', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 3: Misrilal Yadav - Officer Level 6th (assign to Administration Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_misrilal_003', 
        '{"en": "Misrilal Yadav", "ne": "मिश्रीलाल यादव"}', 
        'dept_admin_001', 
        '{"en": "Officer Level 6th", "ne": "अधिकृत स्तर छैठौं"}', 
        3, 
        '9852821003', 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4n', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 4: Sudip Giri - Assistant Technical Assistant (assign to Technical Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_sudip_004', 
        '{"en": "Sudip Giri", "ne": "सुदिप गिरि"}', 
        'dept_technical_004', 
        '{"en": "Assistant Technical Assistant (4th)", "ne": "नायब प्राविधिक सहायक (चौथों)"}', 
        4, 
        '9852821003', 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4r', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 5: Arun Kumar Mahra - Assistant Accountant (assign to Finance Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_arun_005', 
        '{"en": "Arun Kumar Mahra", "ne": "अरुण कुमार महरा"}', 
        'dept_finance_003', 
        '{"en": "Assistant Accountant", "ne": "सह-लेखापाल"}', 
        5, 
        '9862507598', 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4u', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 6: Basanta Kumar Mahato - Office Assistant (assign to Administration Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_basanta_006', 
        '{"en": "Basanta Kumar Mahato", "ne": "बसन्त कुमार महतो"}', 
        'dept_admin_001', 
        '{"en": "Office Assistant", "ne": "क.अ"}', 
        6, 
        '9812071947', 
        NULL, 
        'basantmahato1122@gmail.com', 
        NULL, 
        'cmf125ehf000dp701jahw6t4q', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 7: Lakshman Mandal - Office Helper (assign to Administration Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_lakshman_007', 
        '{"en": "Lakshman Mandal", "ne": "लक्ष्मण मण्डल"}', 
        'dept_admin_001', 
        '{"en": "Office Helper", "ne": "कार्यालय सहयोगी"}', 
        7, 
        '9842826158', 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4v', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 8: Shriram Kamati - Office Assistant (Contract) (assign to Administration Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_shriram_008', 
        '{"en": "Shriram Kamati", "ne": "श्रीराम कामति"}', 
        'dept_admin_001', 
        '{"en": "Office Assistant (Contract)", "ne": "का. स (सेवा करार)"}', 
        8, 
        NULL, 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4o', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 9: Santosh Kumar Yadav - Security Guard Driver (Contract) (assign to Security Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_santosh_009', 
        '{"en": "Santosh Kumar Yadav", "ne": "सन्तोष कुमार यादव"}', 
        'dept_security_006', 
        '{"en": "Security Guard Driver (Contract)", "ne": "ह. स. चा.(सेवा करार )"}', 
        9, 
        NULL, 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4s', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Employee 10: Jasilal Chaudhary - Gardener (Contract) (assign to Maintenance Dept)
INSERT INTO employees ("id", "name", "departmentId", "position", "order", "mobileNumber", "telephone", "email", "roomNumber", "photoMediaId", "isActive", "createdAt", "updatedAt", "showUpInHomepage", "showDownInHomepage") 
VALUES ('emp_jasilal_010', 
        '{"en": "Jasilal Chaudhary", "ne": "जसिलाल चौधरी"}', 
        'dept_maintenance_007', 
        '{"en": "Gardener (Contract)", "ne": "बगैचे (सेवा करार )"}', 
        10, 
        NULL, 
        NULL, 
        NULL, 
        NULL, 
        'cmf125ehf000dp701jahw6t4t', 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP, 
        false, 
        false);

-- Note: All NOT NULL constraints for employees table are satisfied:
-- - id: Unique text IDs for each employee
-- - name: JSONB format with English and Nepali names
-- - departmentId: Valid references to departments created in departments.sql
-- - position: JSONB format with English and Nepali positions
-- - order: Sequential integers
-- - isActive: Set to true for all
-- - createdAt: CURRENT_TIMESTAMP
-- - updatedAt: CURRENT_TIMESTAMP
-- 
-- Department assignments based on job roles:
-- - Agriculture staff → dept_agriculture_002
-- - Administrative staff → dept_admin_001  
-- - Finance staff → dept_finance_003
-- - Technical staff → dept_technical_004
-- - Security staff → dept_security_006
-- - Maintenance staff → dept_maintenance_007