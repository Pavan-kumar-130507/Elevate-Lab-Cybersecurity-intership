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
        error_count = records["status"].isin(
            [401, 403, 404]
        ).sum()

        if unique_paths >= threshold and error_count >= 3:
            alerts.append({
                "ip": ip,
                "threat": "Possible web scanning",
                "count": int(unique_paths),
                "severity": "MEDIUM"
            })

    return alerts


def detect_traffic_spikes(df, threshold=30):
    """
    Detect unusually high Apache request rates.

    threshold: minimum requests from one IP in a one-minute window.
    This is a heuristic, not proof of a DoS attack.
    """

    alerts = []

    required_columns = {"ip", "timestamp"}

    if df.empty or not required_columns.issubset(df.columns):
        return alerts

    data = df[["ip", "timestamp"]].copy()

    data["parsed_time"] = pd.to_datetime(
        data["timestamp"],
        format="%d/%b/%Y:%H:%M:%S %z",
        errors="coerce"
    )

    data = data.dropna(subset=["parsed_time", "ip"])

    if data.empty:
        return alerts

    data["minute"] = data["parsed_time"].dt.floor("min")

    counts = (
        data.groupby(["ip", "minute"])
        .size()
        .reset_index(name="request_count")
    )

    suspicious = counts[counts["request_count"] >= threshold]

    for _, row in suspicious.iterrows():
        alerts.append({
            "ip": str(row["ip"]),
            "threat": "Possible DoS / HTTP traffic spike",
            "count": int(row["request_count"]),
            "time_window": row["minute"].strftime(
                "%Y-%m-%d %H:%M:%S %z"
            ),
            "severity": "HIGH"
        })

    return alerts
