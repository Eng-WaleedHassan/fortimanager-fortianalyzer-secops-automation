-- 1. Top 15 Critical/High IPS Attacks Blocked Across All Branches (30 Days)
SELECT attack, severity, COUNT(*) AS hit_count, COUNT(DISTINCT srcip) AS unique_sources
FROM $log
WHERE $filter AND subtype = 'ips' AND severity IN ('critical', 'high') AND action = 'dropped'
GROUP BY attack, severity
ORDER BY hit_count DESC
LIMIT 15;

-- 2. Administrative Configuration Changes Audit Trail
SELECT from_dtime(dtime) AS change_time, devname, `user` AS admin_user, ui, cfgpath, msg
FROM $log
WHERE $filter AND subtype = 'system' AND logid IN ('0100044547', '0100044546')
ORDER BY dtime DESC
LIMIT 100;
