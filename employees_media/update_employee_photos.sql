-- Update photoMediaId for existing employees
-- These employees are already in the database, we just need to update their photo references

-- Update Mohan Mahatto's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4w', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_mohan_001';

-- Update Baldev Thakur's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4p', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_baldev_002';

-- Update Misrilal Yadav's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4n', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_misrilal_003';

-- Update Sudip Giri's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4r', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_sudip_004';

-- Update Arun Kumar Mahra's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4u', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_arun_005';

-- Update Basanta Kumar Mahato's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4q', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_basanta_006';

-- Update Lakshman Mandal's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4v', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_lakshman_007';

-- Update Shriram Kamati's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4o', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_shriram_008';

-- Update Santosh Kumar Yadav's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4s', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_santosh_009';

-- Update Jasilal Chaudhary's photo
UPDATE employees 
SET "photoMediaId" = 'cmf125ehf000dp701jahw6t4t', 
    "updatedAt" = CURRENT_TIMESTAMP 
WHERE "id" = 'emp_jasilal_010';

-- Photo mapping reference:
-- Mohan Mahatto → cmf125ehf000dp701jahw6t4w (1759611696-dudyrftx5-employee1692940495.jpeg)
-- Baldev Thakur → cmf125ehf000dp701jahw6t4p (1758917850-yq1wat8f-employee1692933183.jpg)
-- Misrilal Yadav → cmf125ehf000dp701jahw6t4n (1758711612-fckpxa1j3l2o-employee1692931999.jpg)
-- Sudip Giri → cmf125ehf000dp701jahw6t4r (1759114465-neop3p7esa16-employee1692935556.jpeg)
-- Arun Kumar Mahra → cmf125ehf000dp701jahw6t4u (1759412016-i14bv21b4m-employee1692938821.jpg)
-- Basanta Kumar Mahato → cmf125ehf000dp701jahw6t4q (1759013908-gisu0b1d1gm8t10-employee1692934805.png)
-- Lakshman Mandal → cmf125ehf000dp701jahw6t4v (1759515003-9cppdpsokdoiy-employee1692939650.jpg)
-- Shriram Kamati → cmf125ehf000dp701jahw6t4o (1758811832-uobqe814l7ls-employee1692932189.png)
-- Santosh Kumar Yadav → cmf125ehf000dp701jahw6t4s (1759212512-yi1nsrvb38pl1-employee1692936509.jpg)
-- Jasilal Chaudhary → cmf125ehf000dp701jahw6t4t (1759317136-seijn4989kps6dr-employee1692937846.jpg)