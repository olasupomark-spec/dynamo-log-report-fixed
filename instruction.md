Process the Apache-style request log at `/app/access.log` and save the completed JSON report as `/app/report.json`. Derive every result directly from the supplied log; do not depend on hint files or precomputed output.

The report must satisfy these five criteria:

1. `/app/report.json` must be valid JSON containing exactly `total_requests`, `unique_client_ips`, `requests_by_path`, and `most_requested_path` as its top-level keys.
2. `total_requests` must equal the number of non-empty records in `/app/access.log`.
3. `unique_client_ips` must contain every distinct client IP exactly once and arrange the values in lexicographic order.
4. `requests_by_path` must map every requested path to its complete frequency, including repeated requests.
5. `most_requested_path` must identify the path with the highest frequency. If multiple paths have that frequency, choose the lexicographically smallest path.

You have 120 seconds to complete the task.
