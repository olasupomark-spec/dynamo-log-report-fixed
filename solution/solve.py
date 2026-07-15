import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
report_path = Path("/app/report.json")

path_counts = Counter()
client_ips = set()
total_requests = 0

request_re = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[0-9.]+"')

for raw_line in log_path.read_text().splitlines():
    line = raw_line.strip()
    if not line:
        continue

    total_requests += 1
    parts = line.split()
    if parts:
        client_ips.add(parts[0])

    match = request_re.search(line)
    if match:
        path_counts[match.group(1)] += 1

if path_counts:
    highest_count = max(path_counts.values())
    most_requested_path = sorted(path for path, count in path_counts.items() if count == highest_count)[0]
else:
    most_requested_path = None

report = {
    "total_requests": total_requests,
    "unique_client_ips": sorted(client_ips),
    "requests_by_path": dict(sorted(path_counts.items())),
    "most_requested_path": most_requested_path,
}

report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"wrote {report_path}")
