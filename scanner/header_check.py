import requests

def check_headers(domain):
    try:
        url = f"https://{domain}"
        res = requests.get(url, timeout=5)

        headers = res.headers
        security_headers = {
            "Content-Security-Policy": headers.get("Content-Security-Policy"),
            "X-Frame-Options": headers.get("X-Frame-Options"),
            "Strict-Transport-Security": headers.get("Strict-Transport-Security"),
            "X-Content-Type-Options": headers.get("X-Content-Type-Options"),
        }

        missing = [k for k, v in security_headers.items() if v is None]

        return {
            "security_headers": security_headers,
            "missing_headers": missing
        }
    except:
        return {
            "security_headers": {},
            "missing_headers": ["ALL"]
        }
