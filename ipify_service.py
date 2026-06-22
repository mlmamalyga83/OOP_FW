import requests


class IpifyService:
    def get_ip(self):
        url = "https://api.ipify.org?format=json"
        try:
            response = requests.get(url)
            response.raise_for_status()
            ip = response.json()["ip"]
            print(f"[INFO] Ваш IP-адрес: {ip}")
            return ip
        except Exception as e:
            print(f"[ERROR] Не удалось получить IP: {e}")
            return None