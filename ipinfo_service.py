import requests


class IpinfoService:
    def get_geo_data(self, ip):
        url = f"https://ipinfo.io/{ip}/geo"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            print(f"[INFO] Город: {data.get('city', 'неизвестен')}")
            return data
        except Exception as e:
            print(f"[ERROR] Не удалось получить геоданные: {e}")
            return None