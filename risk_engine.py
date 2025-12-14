from scanner.ssl_check import check_ssl
from scanner.dns_check import check_dns
from scanner.ip_check import check_ip_info
from scanner.header_check import check_headers


def calculate_risk(domain):
    score = 0
    result = {}

    ssl_res = check_ssl(domain)
    dns_res = check_dns(domain)

    if not ssl_res.get("ssl"):
        score += 30

    if not dns_res.get("ip_address"):
        score += 20
    else:
        ip_info = check_ip_info(dns_res["ip_address"])
        result.update(ip_info)

    header_res = check_headers(domain)
    missing_headers = len(header_res["missing_headers"])
    score += missing_headers * 10

    if score <= 30:
        level = "LOW"
    elif score <= 70:
        level = "MEDIUM"
    else:
        level = "HIGH"

    result.update({
        "domain": domain,
        "risk_score": score,
        "risk_level": level,
        "ssl": ssl_res.get("ssl"),
        "missing_security_headers": header_res["missing_headers"]
    })

    return result

