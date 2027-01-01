import ipaddress
import os
import time
import requests

FEED_URL = (
    "https://raw.githubusercontent.com/firehol/blocklist-ipsets/"
    "master/firehol_level1.netset"
)

CACHE_PATH = "data/firehol_level1.netset"
CACHE_MAX_AGE = 24 * 60 * 60


def load_public_blacklist(
    cache_path=CACHE_PATH,
    max_age_seconds=CACHE_MAX_AGE
):
    os.makedirs(os.path.dirname(cache_path), exist_ok=True)

    use_cache = (
        os.path.exists(cache_path)
        and time.time() - os.path.getmtime(cache_path) < max_age_seconds
    )

    if not use_cache:
        try:
            response = requests.get(
                FEED_URL,
                timeout=15,
                headers={"User-Agent": "LogFileAnalyzer/1.0"}
            )
            response.raise_for_status()

            if len(response.content) > 10 * 1024 * 1024:
                raise ValueError("Threat feed exceeds size limit")

            content = response.text

            # Validate before replacing the existing cache.
            parse_blacklist(content.splitlines())

            with open(cache_path, "w", encoding="utf-8") as file:
                file.write(content)

        except (requests.RequestException, ValueError):
            if not os.path.exists(cache_path):
                return []

    try:
        with open(cache_path, "r", encoding="utf-8") as file:
            return parse_blacklist(file)
    except OSError:
        return []


def parse_blacklist(lines):
    networks = []

    for line in lines:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        try:
            network = ipaddress.ip_network(line, strict=False)

            # Keep only globally routable networks.
            if network.network_address.is_global:
                networks.append(network)

        except ValueError:
            continue

    return networks


def check_ip_blacklist(ip, blacklist):
    try:
        address = ipaddress.ip_address(ip)

        if not address.is_global:
            return False

        for network in blacklist:
            if address.version == network.version and address in network:
                return True

    except ValueError:
        return False

    return False


def check_multiple_ips(ips, blacklist):
    return [
        {
            "ip": ip,
            "blacklisted": check_ip_blacklist(ip, blacklist)
        }
        for ip in ips
    ]
