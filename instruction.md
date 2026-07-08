An Apache style access log is avilable in the working directory as 'access.log' under environment folder.
Analyze the log and create a JSON report name 'report.json' in the working directory under app  folder and  you should alos create this sub folder.

1. `total_requests` — the total number of log entries.
2. `unique_ips` — the number of unique client IP addresses.
3. `status_counts` — an object mapping each HTTP status code to its count.
4. `top_ip` — the client IP address with the most requests.
5. `top_path` — the requested path that appears most frequently.

The output must be valid JSON.