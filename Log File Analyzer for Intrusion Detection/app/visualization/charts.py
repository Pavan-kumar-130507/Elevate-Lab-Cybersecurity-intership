import os
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


def generate_ip_chart(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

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
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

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
