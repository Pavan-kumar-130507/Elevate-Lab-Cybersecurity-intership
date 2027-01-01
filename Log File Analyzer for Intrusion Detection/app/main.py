import os
from flask import Flask, render_template, send_file

from config import (
    LOG_FOLDER,
    REPORT_FOLDER,
    SECRET_KEY
)

from app.parsers.apache_parser import parse_apache_log
from app.parsers.ssh_parser import parse_ssh_log

from app.detection.threat_detector import (
    detect_ssh_bruteforce,
    detect_apache_scanning,
    detect_traffic_spikes
)

from app.visualization.charts import (
    generate_ip_chart,
    generate_status_chart,
    generate_hourly_chart
)

from app.detection.ip_checker import (
    load_public_blacklist,
    check_multiple_ips
)

from app.reports.export_report import export_incident_report


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_FOLDER = os.path.join(BASE_DIR, "static")

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=STATIC_FOLDER
)

app.config["SECRET_KEY"] = SECRET_KEY
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


def analyze_logs():
    apache_path = os.path.join(LOG_FOLDER, "apache", "access.log")
    ssh_path = os.path.join(LOG_FOLDER, "ssh", "auth.log")

    apache = parse_apache_log(apache_path)
    ssh = parse_ssh_log(ssh_path)

    alerts = []

    alerts.extend(detect_ssh_bruteforce(ssh))
    alerts.extend(detect_apache_scanning(apache))
    alerts.extend(detect_traffic_spikes(apache))

    # Check observed IPs against the public threat-intelligence feed.
    observed_ips = set()

    if "ip" in apache.columns:
        observed_ips.update(apache["ip"].dropna().astype(str))

    if "ip" in ssh.columns:
        observed_ips.update(ssh["ip"].dropna().astype(str))

    blacklist = load_public_blacklist()
    reputation_results = check_multiple_ips(
        sorted(observed_ips),
        blacklist
    )

    for result in reputation_results:
        if result["blacklisted"]:
            alerts.append({
                "ip": result["ip"],
                "threat": "IP matched public threat-intelligence feed",
                "severity": "MEDIUM",
                "source": "FireHOL Level 1"
            })

    os.makedirs(STATIC_FOLDER, exist_ok=True)

    generate_ip_chart(
        apache,
        os.path.join(STATIC_FOLDER, "ip_chart.png")
    )

    generate_status_chart(
        apache,
        os.path.join(STATIC_FOLDER, "status_chart.png")
    )

    generate_hourly_chart(
        apache,
        os.path.join(STATIC_FOLDER, "hourly_chart.png")
    )

    return apache, ssh, alerts


@app.route("/")
def dashboard():
    apache, ssh, alerts = analyze_logs()

    stats = {
        "apache_records": len(apache),
        "ssh_records": len(ssh),
        "total_alerts": len(alerts),
        "high_alerts": sum(
            alert["severity"] == "HIGH" for alert in alerts
        )
    }

    return render_template(
        "index.html",
        stats=stats,
        alerts=alerts,
        apache=apache.to_dict(orient="records")
    )


@app.route("/download-report")
def download_report():
    _, _, alerts = analyze_logs()

    report_path = os.path.join(
        REPORT_FOLDER,
        "security_incident_report.pdf"
    )

    export_incident_report(alerts, report_path)

    return send_file(
        report_path,
        as_attachment=True,
        download_name="security_incident_report.pdf"
    )


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
