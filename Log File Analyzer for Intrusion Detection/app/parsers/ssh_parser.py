import re
import pandas as pd

FAILED_PATTERN = re.compile(
    r'(?P<timestamp>\w{3}\s+\d+\s+\d{2}:\d{2}:\d{2}).*?'
    r'Failed password for (?:invalid user )?'
    r'(?P<user>\S+) from (?P<ip>\d{1,3}(?:\.\d{1,3}){3})'
)

SUCCESS_PATTERN = re.compile(
    r'(?P<timestamp>\w{3}\s+\d+\s+\d{2}:\d{2}:\d{2}).*?'
    r'Accepted password for (?P<user>\S+) from '
    r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3})'
)


def parse_ssh_log(file_path):
    records = []

    with open(file_path, encoding="utf-8", errors="replace") as file:
        for line_number, line in enumerate(file, 1):
            match = FAILED_PATTERN.search(line)
            event = "FAILED_LOGIN"

            if not match:
                match = SUCCESS_PATTERN.search(line)
                event = "SUCCESSFUL_LOGIN"

            if match:
                row = match.groupdict()
                row["event"] = event
                row["line_number"] = line_number
                records.append(row)

    return pd.DataFrame(
        records,
        columns=[
            "timestamp", "user", "ip", "event", "line_number"
        ]
    )
