"""Cliente HTTP reutilizable para las pruebas de API (JSONPlaceholder)."""
import requests

from utils.logger import get_logger

BASE_URL = "https://jsonplaceholder.typicode.com"


class ApiClient:
    def __init__(self, base_url: str = BASE_URL, timeout: int = 10):
        self.base_url = base_url
        self.timeout = timeout
        self.log = get_logger("ApiClient")

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        self.log.info("%s %s | params/body: %s", method, url, kwargs.get("json") or kwargs.get("params") or "-")
        response = requests.request(method, url, timeout=self.timeout, **kwargs)
        self.log.info("<- %s en %.0f ms", response.status_code, response.elapsed.total_seconds() * 1000)
        return response

    def get(self, path: str, **kwargs):
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self._request("POST", path, **kwargs)

    def put(self, path: str, **kwargs):
        return self._request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs):
        return self._request("DELETE", path, **kwargs)
