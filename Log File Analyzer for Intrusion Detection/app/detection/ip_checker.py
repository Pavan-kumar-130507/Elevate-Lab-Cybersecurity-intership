import ipaddress

def check_ip_blacklist(ip, blacklist):
    try:
        address = ipaddress.ip_address(ip)

        if not address.is_global:
            return False

        return str(address) in blacklist

    except ValueError:
        return False


def check_multiple_ips(ips, blacklist):
    results = []

    for ip in ips:
        results.append({
            "ip": ip,
            "blacklisted": check_ip_blacklist(ip, blacklist)
        })

    return results
