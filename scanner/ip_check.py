import requests

def check_ip_info(ip):
    try:
        res = requests.get(f"https://ipapi.co/{ip}/json/", timeout=3).json()
        return {
            "country": res.get("country_name"),
            "org": res.get("org")
        }
    except:
        return {}
