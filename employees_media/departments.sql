-- Insert departments with proper NOT NULL constraints satisfied
-- Based on departments table schema with required fields: id, departmentName (jsonb), order, isActive, createdAt, updatedAt

-- Insert departments with proper NOT NULL constraints satisfied
-- Based on departments table schema with required fields: id, departmentName (jsonb), order, isActive, createdAt, updatedAt

-- Main departments first (no parentId dependencies)

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_admin_001', 
        '{"en": "Administration Department", "ne": "प्रशासन विभाग"}', 
        NULL, 
        NULL, 
        1, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_agriculture_002', 
        '{"en": "Agriculture Department", "ne": "कृषि विभाग"}', 
        NULL, 
        NULL, 
        2, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_finance_003', 
        '{"en": "Finance Department", "ne": "वित्त विभाग"}', 
        NULL, 
        NULL, 
        3, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_technical_004', 
        '{"en": "Technical Department", "ne": "प्राविधिक विभाग"}', 
        NULL, 
        NULL, 
        4, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_hr_005', 
        '{"en": "Human Resources", "ne": "मानव संसाधन"}', 
        NULL, 
        NULL, 
        5, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_security_006', 
        '{"en": "Security Department", "ne": "सुरक्षा विभाग"}', 
        NULL, 
        NULL, 
        6, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_maintenance_007', 
        '{"en": "Maintenance Department", "ne": "मर्मतसम्भार विभाग"}', 
        NULL, 
        NULL, 
        7, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

-- Sub-departments with proper parent references
INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_crop_protection_008', 
        '{"en": "Crop Protection Unit", "ne": "बाली संरक्षण एकाई"}', 
        'dept_agriculture_002', 
        NULL, 
        8, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_extension_009', 
        '{"en": "Extension Services", "ne": "विस्तार सेवा"}', 
        'dept_agriculture_002', 
        NULL, 
        9, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

INSERT INTO departments ("id", "departmentName", "parentId", "departmentHeadId", "order", "isActive", "createdAt", "updatedAt") 
VALUES ('dept_accounts_010', 
        '{"en": "Accounts Section", "ne": "लेखा शाखा"}', 
        'dept_finance_003', 
        NULL, 
        10, 
        true, 
        CURRENT_TIMESTAMP, 
        CURRENT_TIMESTAMP);

-- Note: This script is for PostgreSQL database
-- All NOT NULL constraints for departments table are satisfied:
-- - id: Fixed text IDs for consistent references
-- - departmentName: JSONB format with English and Nepali names
-- - order: Sequential integers starting from 1
-- - isActive: Set to true for all
-- - createdAt: CURRENT_TIMESTAMP
-- - updatedAt: CURRENT_TIMESTAMP
-- 
-- Fixed IDs are used to avoid foreign key constraint issues with parentId references
-- Main departments are created first, then sub-departments with valid parent references