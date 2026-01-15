--Clinical Trials Analysis

--1. Top 5 Sponsors by Study Volume
--Who is funding the most research in these biomarkers?*

SELECT 
    "Sponsor", 
    COUNT(*) as "Study Count"
FROM trials
GROUP BY "Sponsor"
ORDER BY "Study Count" DESC
LIMIT 5;

--2. Clinical Trial Phase Distribution
--What is the maturity of the research pipeline?*

SELECT 
    "Phase", 
    COUNT(*) as "Study Count",
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM trials), 1) || '%' as "Percentage"
FROM trials
GROUP BY "Phase"
ORDER BY "Study Count" DESC;


--3. Average Enrollment Size by Phase
--How large are these studies on average?*

SELECT 
    "Phase", 
    ROUND(AVG("Enrollment Count"), 0) as "Avg Enrollment",
    MIN("Enrollment Count") as "Min",
    MAX("Enrollment Count") as "Max"
FROM trials
WHERE "Enrollment Count" IS NOT NULL
GROUP BY "Phase"
ORDER BY "Avg Enrollment" DESC;


--4. Recruitment Status Overview
--Where are the opportunities for patient participation?*

SELECT 
    "Status", 
    COUNT(*) as "Count"
FROM trials
GROUP BY "Status"
ORDER BY "Count" DESC;


--5. Top 5 Largest Recruiting Studies
--What are the massive scale studies currently open?*

SELECT 
    "NCT ID", 
    SUBSTR("Study Title", 1, 50) || '...' as "Short Title",
    "Sponsor",
    "Phase",
    "Enrollment Count"
FROM trials
WHERE "Status" = 'RECRUITING' 
ORDER BY "Enrollment Count" DESC
LIMIT 5;

