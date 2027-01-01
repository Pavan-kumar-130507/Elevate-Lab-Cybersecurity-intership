import re
import pandas as pd

APACHE_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ '
    r'\[(?P<timestamp>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]+" '
    r'(?P<status>\d{3}) (?P<size>\S+)'
)

def parse_apache_log(file_path):
    records = []

    with open(file_path, "r", encoding="utf-8", errors="replace") as file:
        for line_number, line in enumerate(file, 1):
            match = APACHE_PATTERN.search(line)

            if match:
                row = match.groupdict()
                row["status"] = int(row["status"])
                row["line_number"] = line_number
                records.append(row)

    return pd.DataFrame(records)
