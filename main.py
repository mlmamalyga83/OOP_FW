import os
import json
import datetime

from dotenv import load_dotenv

from ipify_service import IpifyService
from ipinfo_service import IpinfoService
from yadisk_service import YaDiskService


def main():
    load_dotenv()
    token = os.getenv("YA_DISK_TOKEN")

    if not token:
        print("[ERROR] Токен Яндекс.Диска не найден. Проверьте файл .env")
        return

    ip_service = IpifyService()
    ip = ip_service.get_ip()
    if not ip:
        return

    geo_service = IpinfoService()
    geo_data = geo_service.get_geo_data(ip)
    if not geo_data:
        return

    data = {
        "ip": geo_data.get("ip"),
        "city": geo_data.get("city"),
        "region": geo_data.get("region"),
        "country": geo_data.get("country"),
        "location": geo_data.get("loc"),
        "org": geo_data.get("org"),
        "timezone": geo_data.get("timezone"),
        "source": "ipinfo.io",
        "timestamp": datetime.datetime.now().isoformat()
    }

    local_filename = "ip_data.json"
    with open(local_filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[INFO] JSON-файл сохранён: {local_filename}")

    ya_service = YaDiskService(token)
    folder_created = ya_service.create_folder("HW_OOP_1")
    if not folder_created:
        return

    uploaded = ya_service.upload_file(local_filename, "HW_OOP_1/ip_data.json")
    if not uploaded:
        return

    os.remove(local_filename)
    print(f"[INFO] Локальный файл {local_filename} удалён")
    print("[INFO] Программа завершена успешно.")


if __name__ == "__main__":
    main()