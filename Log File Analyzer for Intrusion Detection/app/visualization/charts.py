import os
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


def prepare_output(output_path):
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def generate_ip_chart(df, output_path):
    prepare_output(output_path)

    if df.empty:
        return None

    counts = df["ip"].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(9, 5))
    counts.plot(kind="bar", ax=ax)

    ax.set_title("Apache Requests by IP Address")
    ax.set_xlabel("IP Address")
    ax.set_ylabel("Number of Requests")
    ax.tick_params(axis="x", rotation=30)

    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)

    return output_path


def generate_status_chart(df, output_path):
    prepare_output(output_path)

    if df.empty:
        return None

    counts = df["status"].value_counts().sort_index()

    fig, ax = plt.subplots(figsize=(8, 4))
    counts.plot(kind="bar", ax=ax)

    ax.set_title("HTTP Response Status Distribution")
    ax.set_xlabel("HTTP Status")
    ax.set_ylabel("Count")

    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)

    return output_path


def generate_hourly_chart(df, output_path):
    """
    Visualize Apache request counts by hour of day.
    """

    prepare_output(output_path)

    if df.empty or "timestamp" not in df.columns:
        return None

    data = df.copy()

    data["parsed_time"] = pd.to_datetime(
        data["timestamp"],
        format="%d/%b/%Y:%H:%M:%S %z",
        errors="coerce"
    )

    data = data.dropna(subset=["parsed_time"])

    if data.empty:
        return None

    data["hour"] = data["parsed_time"].dt.hour

    counts = (
        data.groupby("hour")
        .size()
        .reindex(range(24), fill_value=0)
    )

    peak_hour = int(counts.idxmax())

    fig, ax = plt.subplots(figsize=(10, 5))

    counts.plot(kind="bar", ax=ax)

    ax.set_title(
        f"Apache Access by Hour | Peak: {peak_hour:02d}:00"
    )
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Number of Requests")
    ax.set_xticks(range(24))
    ax.set_xticklabels(
        [f"{hour:02d}:00" for hour in range(24)],
        rotation=45
    )

    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)

    return output_path
