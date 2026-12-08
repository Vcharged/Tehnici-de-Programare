import requests
from arsenal.comun import TIMEOUT


def cere(url: str, **kw):
    return requests.get(url, timeout=TIMEOUT, **kw)


def exista(url: str) -> bool:
    try:
        return cere(url).status_code == 200
    except requests.RequestException:
        return False
