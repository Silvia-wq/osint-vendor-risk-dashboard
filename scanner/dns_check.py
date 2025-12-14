import socket

def check_dns(domain):
    try:
        ip = socket.gethostbyname(domain)
        return {"ip_address": ip}
    except:
        return {"ip_address": None}
