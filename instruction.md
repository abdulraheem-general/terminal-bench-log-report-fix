Analyze the Apache access log located at /app/access.log.

Generate a JSON report and save it to:

/app/report.json

The JSON report must contain the following fields:

- total_requests
- unique_ips
- top_path

Success Criteria:

1. total_requests must equal the total number of requests in the access log.
2. unique_ips must equal the number of unique client IP addresses.
3. top_path must contain the most frequently requested request path.
4. Write the output as valid JSON to /app/report.json.

Do not modify the input log file.