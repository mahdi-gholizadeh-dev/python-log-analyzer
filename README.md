# Server Log Analyzer 🚀

A Python-based automation tool to parse server access logs, detect HTTP errors (such as 500 Internal Server Errors), and generate automated incident reports.

## Features
- **Log Parsing:** Reads and processes large server log files line by line efficiently.
- **Error Detection:** Filters and tracks HTTP 500 status codes.
- **Data Aggregation:** Calculates error frequencies per IP and URL using Python dictionaries.
- **Automated Reporting:** Generates a structured `report.txt` file summarizing the most problematic endpoints and IP addresses.

## How to Run
1. Ensure Python 3.x is installed.
2. Place your log file named `server.log.txt` in the project root directory.
3. Run the script:
```bash
   python mashkooktarin_ip.py
   
