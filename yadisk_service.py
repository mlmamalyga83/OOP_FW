import requests


class YaDiskService:
    def __init__(self, token):
        self.token = token
        self.base_url = "https://cloud-api.yandex.net/v1/disk/"

    def _headers(self):
        return {"Authorization": f"OAuth {self.token}"}

    def create_folder(self, path):
        url = f"{self.base_url}resources?path={path}"
        try:
            response = requests.put(url, headers=self._headers())
            if response.status_code == 201:
                print(f"[INFO] Папка '{path}' создана на Яндекс.Диске")
                return True
            elif response.status_code == 409:
                print(f"[INFO] Папка '{path}' уже существует")
                return True
            else:
                response.raise_for_status()
        except Exception as e:
            print(f"[ERROR] Не удалось создать папку: {e}")
            return False

    def _get_upload_url(self, remote_path):
        url = f"{self.base_url}resources/upload?path={remote_path}"
        response = requests.get(url, headers=self._headers())
        response.raise_for_status()
        return response.json()["href"]

    def upload_file(self, local_path, remote_path):
        try:
            href = self._get_upload_url(remote_path)
            with open(local_path, "rb") as f:
                response = requests.put(href, files={"file": f})
            response.raise_for_status()
            print(f"[INFO] Файл загружен на Яндекс.Диск: {remote_path}")
            return True
        except Exception as e:
            print(f"[ERROR] Не удалось загрузить файл: {e}")
            return False