import pandas as pd

def detect_ssh_bruteforce(df, threshold=5):
    alerts = []

    if df.empty:
        return alerts

    failed = df[df["event"] == "FAILED_LOGIN"]

    counts = failed.groupby("ip").size()

    for ip, count in counts.items():
        if count >= threshold:
            alerts.append({
                "ip": ip,
                "threat": "Possible SSH brute-force",
                "count": int(count),
                "severity": "HIGH"
            })

    return alerts


def detect_apache_scanning(df, threshold=10):
    alerts = []

    if df.empty:
        return alerts

    grouped = df.groupby("ip")

    for ip, records in grouped:
        unique_paths = records["path"].nunique()
        error_count = records["status"].isin([401, 403, 404]).sum()

        if unique_paths >= threshold and error_count >= 3:
            alerts.append({
                "ip": ip,
                "threat": "Possible web scanning",
                "count": int(unique_paths),
                "severity": "MEDIUM"
            })

    return alerts


def detect_traffic_spikes(df, threshold=30):
    alerts = []

    if df.empty:
        return alerts

    data = df.copy()
    data["parsed_time"] = pd.to_datetime(
        data["timestamp"],
        format="%d/%b/%Y:%H:%M:%S %z",
        errors="coerce"
    )

    data = data.dropna(subset=["parsed_time"])

    counts = (
        data.set_index("parsed_time")
        .groupby("ip")
        .resample("1min")
        .size()
    )

    for (ip, minute), count in counts.items():
        if count >= threshold:
            alerts.append({
                "ip": ip,
                "threat": "Unusual traffic spike - investigate",
                "count": int(count),
                "severity": "HIGH"
            })

    return alerts
