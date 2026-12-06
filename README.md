# Failed Login Detector

A small Python + SQLite project that reads a login log file, stores the entries in a database, and finds IP addresses with repeated failed logins (possible brute force attempts).

## How it works
1. Reads login_log.txt (time, IP, username, status)
2. Stores the data in a SQLite database
3. Uses a SQL query (GROUP BY + HAVING) to find IPs with 3 or more failed logins
4. Prints a report with recommended actions

## How to run
python detector.py

## Notes
- Sample data only. It is a small learning project, built with AI assistance.
- Limitations: no real-time detection, no time window check.
