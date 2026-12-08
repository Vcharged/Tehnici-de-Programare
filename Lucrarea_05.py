import time
import urllib.request
import requests
from requests import get
import requests as rq

URL_BAZA = "https://cybercor.org"
TIMP_LIMITA = 10

# --- Exercitiul 1 ---
print(requests.__version__)

# --- Exercitiul 2 ---
try:
    raspuns = requests.get(URL_BAZA, timeout=TIMP_LIMITA)
    print(raspuns.status_code)

    time.sleep(1)
    raspuns = get(URL_BAZA, timeout=TIMP_LIMITA)
    print(raspuns.status_code)
except requests.RequestException as err:
    print(err)

# --- Exercitiul 3 ---
time.sleep(1)
try:
    raspuns = rq.get(URL_BAZA, timeout=TIMP_LIMITA)
    print(raspuns.status_code)
except requests.RequestException as err:
    print(err)

# --- Exercitiul 4 ---
time.sleep(1)
try:
    with urllib.request.urlopen(URL_BAZA, timeout=TIMP_LIMITA) as conn:
        print(conn.status)
        continut = conn.read().decode("utf-8", errors="replace")
        print(continut[:200])
except Exception as err:
    print(err)

# --- Exercitiul 5 ---
print(dir(requests))

# --- Exercitiul 6 ---
help(requests.get)

time.sleep(1)
try:
    raspuns = requests.get(URL_BAZA, timeout=TIMP_LIMITA)
    print(raspuns.status_code)
except requests.RequestException as err:
    print(err)

# --- Exercitiul 7 ---
time.sleep(1)
try:
    t_start = time.perf_counter()
    raspuns = requests.get(URL_BAZA, timeout=TIMP_LIMITA)
    t_final = time.perf_counter()

    print(t_final - t_start)
    print(raspuns.elapsed.total_seconds())
except requests.RequestException as err:
    print(err)

# --- Exercitiul 8 ---
try:
    import bs4
except ImportError:
    print("Instalati modulul cu: pip install beautifulsoup4")


# ==========================================
# Partea II (Exercitiile 9 - 20)
# ==========================================
import time
import requests

URL_BAZA = "https://cybercor.org"
URL_TEST = "https://httpbin.org"
TIMP_LIMITA = 10

try:
    r = requests.get(URL_BAZA, timeout=TIMP_LIMITA)

    # --- Exercitiul 9 ---
    print(r.status_code)
    print(r.ok)
    print(r.url)
    print(r.encoding)

    # --- Exercitiul 10 ---
    try:
        r.raise_for_status()
        time.sleep(1)
        r_inexistent = requests.get(f"{URL_BAZA}/this-page-does-not-exist", timeout=TIMP_LIMITA)
        r_inexistent.raise_for_status()
    except requests.HTTPError:
        print("Pagina nu exista sau a returnat o eroare HTTP.")

    # --- Exercitiul 11 ---
    for cheie, val in r.headers.items():
        print(f"{cheie} : {val}")

    # --- Exercitiul 12 ---
    for antet in ("Server", "Content-Type", "content-type"):
        print(r.headers.get(antet, "lipseste"))

    # --- Exercitiul 13 ---
    print(r.text.lower().count("cyber"))

    # --- Exercitiul 14 ---
    cod_html = r.text
    cod_mic = cod_html.lower()
    try:
        poz_start = cod_mic.index("<title>") + len("<title>")
        poz_stop = cod_mic.index("</title>", poz_start)
        titlu_pagina = cod_html[poz_start:poz_stop].strip()
    except ValueError:
        titlu_pagina = "Titlu negasit"
    print(titlu_pagina)

    # --- Exercitiul 15 ---
    linii_html = cod_html.splitlines()
    print(len(linii_html))
    if linii_html:
        lungime_maxima = max(len(linie) for linie in linii_html)
        print(lungime_maxima)

    # --- Exercitiul 16 ---
    print("Conexiune securizata" if r.url.startswith("https://") else "Conexiune nesecurizata")

    # --- Exercitiul 17 ---
    time.sleep(1)
    r_redir = requests.get("http://cybercor.org", timeout=TIMP_LIMITA)
    for pas in r_redir.history:
        print(pas.status_code, pas.url)
    print(r_redir.url)

    # --- Exercitiul 18 ---
    time.sleep(1)
    r_head = requests.head(URL_BAZA, timeout=TIMP_LIMITA)
    time.sleep(1)
    r_get = requests.get(URL_BAZA, timeout=TIMP_LIMITA)

    print(len(r_head.content))
    print(len(r_get.content))

    # --- Exercitiul 19 ---
    if len(r.cookies) > 0:
        for c in r.cookies:
            print(c.name, c.secure)
    else:
        print("Niciun cookie setat")

except requests.RequestException as err:
    print(err)

# --- Exercitiul 20 ---
time.sleep(1)
try:
    with requests.Session() as sesiune:
        sesiune.headers.update({"User-Agent": "WebLab-Student"})
        resp_echo = sesiune.get(f"{URL_TEST}/headers", timeout=TIMP_LIMITA)
        resp_echo.raise_for_status()
        print(resp_echo.json().get("headers", {}))
except (requests.RequestException, ValueError) as err:
    print(err)


# ==========================================
# Partea III (Exercitiile 21 - 34)
# ==========================================
import time
import requests

URL_BAZA = "https://cybercor.org"
TIMP_LIMITA = 10


# --- Exercitiul 21 ---
def fetch(url: str, timeout: int = 10):
    """Trimite o cerere GET cu o pauza de o secunda."""
    time.sleep(1)
    return requests.get(url, timeout=timeout)


# --- Exercitiul 22 ---
def get_status(url: str) -> int:
    """Obtine status code-ul HTTP pentru URL-ul dat."""
    return fetch(url).status_code


# --- Exercitiul 23 ---
def fetch_timeout(url: str, timeout: int = 10):
    """Executa cererea folosind valoarea de timeout specificata."""
    return fetch(url, timeout=timeout)


# --- Exercitiul 24 ---
def get_title(html: str) -> str:
    """Cauta si returneaza continutul tag-ului title."""
    html_mic = html.lower()
    try:
        inceput = html_mic.index("<title>") + 7
        sfarsit = html_mic.index("</title>", inceput)
        return html[inceput:sfarsit].strip()
    except ValueError:
        return "Titlu negasit"


# --- Exercitiul 25 ---
def show_docstring():
    """Listeaza documentatia functiei get_title."""
    help(get_title)


# --- Exercitiul 26 ---
def check_type_hints():
    """Testeaza apelul cu un tip de date invalid."""
    try:
        return get_status(123)
    except (requests.RequestException, TypeError, ValueError):
        return None


# --- Exercitiul 27 ---
def page_exists(url: str) -> bool:
    """Intoarce True daca pagina raspunde cu un cod de succes."""
    try:
        return fetch(url).ok
    except requests.RequestException:
        return False


# --- Exercitiul 28 ---
def check_paths(base: str, paths: list) -> dict:
    """Verifica statusul HTTP pentru o lista de rute relative."""
    rezultate = {}
    baza_curata = base.rstrip("/")
    for cale in paths:
        try:
            rezultate[cale] = get_status(f"{baza_curata}{cale}")
        except requests.RequestException:
            rezultate[cale] = None
    return rezultate


# --- Exercitiul 29 ---
def get_header(url: str, name: str, default="lipseste"):
    """Citeste valoarea unui anumit header din raspuns."""
    resp = fetch(url)
    return resp.headers.get(name, default)


# --- Exercitiul 30 ---
def security_headers(url: str) -> dict:
    """Verifica prezenta principalelor antete de securitate."""
    lista_antete = (
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Referrer-Policy",
    )
    resp = fetch(url)
    return {antet: (antet in resp.headers) for antet in lista_antete}


# --- Exercitiul 31 ---
def score_headers(results: dict) -> str:
    """Formateaza scorul antetelor prezente raportat la total."""
    prezente = sum(1 for val in results.values() if val)
    return f"{prezente}/{len(results)}"


# --- Exercitiul 32 ---
def fetch_robots(base: str):
    """Descarca continutul fisierului robots.txt de pe server."""
    try:
        resp = fetch(f"{base.rstrip('/')}/robots.txt")
        resp.raise_for_status()
        return resp.text
    except requests.RequestException:
        return None


def disallowed_paths(robots_text) -> list:
    """Parseaza directivele Disallow din robots.txt."""
    if not robots_text:
        return []

    cai_blocate = []
    for linie in robots_text.splitlines():
        fara_comentariu, _, _ = linie.partition("#")
        linie_curata = fara_comentariu.strip()
        if linie_curata.lower().startswith("disallow:"):
            _, _, valoare = linie_curata.partition(":")
            cale = valoare.strip()
            if cale:
                cai_blocate.append(cale)
    return cai_blocate


# --- Exercitiul 33 ---
def response_times(*urls: str) -> dict:
    """Masoara durata de raspuns in secunde pentru fiecare URL."""
    timpi = {}
    for u in urls:
        try:
            resp = fetch(u)
            timpi[u] = resp.elapsed.total_seconds()
        except requests.RequestException:
            timpi[u] = None
    return timpi


# --- Exercitiul 34 ---
def log(message: str, **details):
    """Afiseaza un mesaj insotit de perechi cheie=valoare."""
    segmente = [message] + [f"{k}={v}" for k, v in details.items()]
    print(" | ".join(segmente))


def safe_call(function, *args, **kwargs):
    """Apeleaza o functie si prinde eventualele exceptii de retea sau tip."""
    try:
        return function(*args, **kwargs)
    except (requests.RequestException, TypeError, ValueError) as err:
        print(err)
        return None


if __name__ == "__main__":
    # --- Exercitiul 21 ---
    r_test = safe_call(fetch, URL_BAZA)
    if r_test is not None:
        print(r_test.status_code)

    # --- Exercitiul 22 ---
    for ruta in ("/", "/robots.txt", "/sitemap.xml"):
        print(ruta, safe_call(get_status, f"{URL_BAZA}{ruta}"))

    # --- Exercitiul 23 ---
    r1 = safe_call(fetch_timeout, URL_BAZA)
    r2 = safe_call(fetch_timeout, URL_BAZA, timeout=3)
    if r1 is not None:
        print(r1.status_code)
    if r2 is not None:
        print(r2.status_code)

    # --- Exercitiul 24 ---
    if r_test is not None:
        print(get_title(r_test.text))

    # --- Exercitiul 25 ---
    show_docstring()

    # --- Exercitiul 26 ---
    print(check_type_hints())

    # --- Exercitiul 27 ---
    print(page_exists("https://this-domain-does-not-exist.invalid"))

    # --- Exercitiul 28 ---
    print(check_paths(URL_BAZA, ["/", "/robots.txt", "/sitemap.xml"]))

    # --- Exercitiul 29 ---
    print(safe_call(get_header, URL_BAZA, name="Server"))

    # --- Exercitiul 30 ---
    antete_sec = safe_call(security_headers, URL_BAZA)
    print(antete_sec)

    # --- Exercitiul 31 ---
    if antete_sec is not None:
        print(score_headers(antete_sec))

    # --- Exercitiul 32 ---
    continut_robots = fetch_robots(URL_BAZA)
    print(disallowed_paths(continut_robots))
    print(disallowed_paths(None))

    # --- Exercitiul 33 ---
    print(response_times(URL_BAZA, f"{URL_BAZA}/robots.txt"))

    # --- Exercitiul 34 ---
    log("verificat", url=URL_BAZA, status=200)


# ==========================================
# Partea IV (Exercitiile 35 - 43)
# ==========================================
import hashlib
import json
import re
import socket
import ssl
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin
import requests

URL_BAZA = "https://cybercor.org"
TIMP_LIMITA = 10


# --- Exercitiul 35 ---
def parse_address(url: str) -> dict:
    """Imparte un URL in componentele sale de baza."""
    u = urlparse(url)
    return {
        "scheme": u.scheme,
        "netloc": u.netloc,
        "path": u.path,
        "query": u.query,
        "fragment": u.fragment,
    }


# --- Exercitiul 36 ---
def absolute_links(base: str, links: list) -> list:
    """Converteste linkurile relative in adrese URL absolute."""
    baza_slash = f"{base.rstrip('/')}/"
    return [urljoin(baza_slash, legatura) for legatura in links]


# --- Exercitiul 37 ---
def extract_links(html: str) -> list:
    """Extrage toate valorile href unice pastrand ordinea aparitiei."""
    unice = []
    vazute = set()
    for potrivire in re.finditer(r'href="([^"]+)"', html):
        href = potrivire.group(1)
        if href not in vazute:
            vazute.add(href)
            unice.append(href)
    return unice


# --- Exercitiul 38 ---
def split_links(links: list, domain: str) -> tuple:
    """Clasifica linkurile in interne (acelasi domeniu) si externe."""
    baza = domain if "://" in domain else f"https://{domain}"
    gazda_tinta = (urlparse(baza).hostname or "").lower()
    baza_slash = f"{baza.rstrip('/')}/"

    interne, externe = [], []
    for legatura in links:
        url_complet = urljoin(baza_slash, legatura)
        u = urlparse(url_complet)
        if u.scheme in ("http", "https") and u.hostname:
            if u.hostname.lower() == gazda_tinta:
                interne.append(url_complet)
            else:
                externe.append(url_complet)
    return interne, externe


# --- Exercitiul 39 ---
class ImageFinder(HTMLParser):
    """Parser HTML pentru colectarea atributelor src ale imaginilor."""

    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "img":
            return
        for nume_attr, val_attr in attrs:
            if nume_attr.lower() == "src" and val_attr is not None:
                self.images.append(val_attr)
                break


# --- Exercitiul 40 ---
def page_fingerprint(url: str) -> str:
    """Genereaza amprenta SHA-256 a continutului brut al paginii."""
    time.sleep(1)
    resp = requests.get(url, timeout=TIMP_LIMITA)
    return hashlib.sha256(resp.content).hexdigest()


# --- Exercitiul 41 ---
def save_headers(response) -> dict:
    """Scrie antetele in headers.json si le reciteste din fisier."""
    with open("headers.json", "w", encoding="utf-8") as fisier_out:
        json.dump(dict(response.headers), fisier_out, indent=2)

    with open("headers.json", "r", encoding="utf-8") as fisier_in:
        return json.load(fisier_in)


# --- Exercitiul 42 ---
def resolve(hostname: str) -> str:
    """Rezolva numele de domeniu la adresa IPv4."""
    return socket.gethostbyname(hostname)


# --- Exercitiul 43 ---
def cert_days_left(hostname: str) -> int:
    """Calculeaza cate zile mai este valabil certificatul SSL/TLS."""
    ctx = ssl.create_default_context()
    with socket.create_connection((hostname, 443), timeout=TIMP_LIMITA) as conexiune:
        with ctx.wrap_socket(conexiune, server_hostname=hostname) as conexiune_tls:
            data_expirare = conexiune_tls.getpeercert()["notAfter"]

    secunde_exp = ssl.cert_time_to_seconds(data_expirare)
    dt_expirare = datetime.fromtimestamp(secunde_exp, tz=timezone.utc)
    dt_acum = datetime.now(timezone.utc)
    return (dt_expirare - dt_acum).days


if __name__ == "__main__":
    # --- Exercitiul 35 ---
    print(parse_address("https://cybercor.org/path?x=1#top"))

    # --- Exercitiul 36 ---
    print(absolute_links(URL_BAZA, ["/about", "contact.html", "../index.html"]))

    # --- Exercitiul 39 (test local) ---
    html_proba = """
    <html><body>
        <img src="/logo.png" alt="Logo">
        <IMG SRC="poza.jpg">
        <img alt="imagine fara src">
        <img src="https://cdn.example.com/banner.webp" />
        <a href="/despre">Nu este imagine</a>
    </body></html>
    """
    cautator = ImageFinder()
    cautator.feed(html_proba)
    assert cautator.images == ["/logo.png", "poza.jpg", "https://cdn.example.com/banner.webp"]

    # --- Exercitiul 37, 38, 39, 41 ---
    time.sleep(1)
    try:
        resp = requests.get(URL_BAZA, timeout=TIMP_LIMITA)
        resp.raise_for_status()
        pagina_html = resp.text

        legaturi = extract_links(pagina_html)
        print(legaturi)

        interne, externe = split_links(legaturi, URL_BAZA)
        print(len(interne), len(externe))

        cautator = ImageFinder()
        cautator.feed(pagina_html)
        print(cautator.images)
        print(pagina_html.lower().count("<img"))

        antete_salvate = save_headers(resp)
        print(antete_salvate.get("Content-Type", "lipseste"))
    except requests.RequestException as err:
        print(err)

    # --- Exercitiul 40 ---
    try:
        amprenta1 = page_fingerprint(URL_BAZA)
        amprenta2 = page_fingerprint(URL_BAZA)
        print(amprenta1)
        print(amprenta2)
        print(amprenta1 == amprenta2)
    except requests.RequestException as err:
        print(err)

    # --- Exercitiul 42 ---
    try:
        print(resolve("cybercor.org"))
    except OSError as err:
        print(err)

    # --- Exercitiul 43 ---
    try:
        print(cert_days_left("cybercor.org"))
    except (OSError, ssl.SSLError, KeyError, ValueError) as err:
        print(err)


# ==========================================
# Partea V (Exercitiile 44 - 50)
# ==========================================
import csv
import json
import re
import socket
import ssl
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse
import requests

URL_BAZA = "https://cybercor.org"
TIMP_LIMITA = 10
FOLDER_CURENT = Path(__file__).resolve().parent

# --- Exercitiul 47 ---
DEFAULT_HEADERS = {
    "User-Agent": "WebLab-Student"
}


# --- Exercitiul 44 ---
def fetch(url: str, timeout: int = TIMP_LIMITA):
    """Trimite o cerere GET cu antetele implicite si pauza de 1s."""
    time.sleep(1)
    return requests.get(url, timeout=timeout, headers=DEFAULT_HEADERS)


def get_status(url: str) -> int:
    """Returneaza codul de stare HTTP."""
    return fetch(url).status_code


def get_title(html: str) -> str:
    """Extrage textul din interiorul tag-ului title."""
    html_mic = html.lower()
    try:
        inceput = html_mic.index("<title>") + 7
        sfarsit = html_mic.index("</title>", inceput)
        return html[inceput:sfarsit].strip()
    except ValueError:
        return "Titlu negasit"


def security_headers(url: str, response=None) -> dict:
    """Verifica antetele de securitate dintr-un raspuns existent sau nou."""
    resp = response if response is not None else fetch(url)
    lista_antete = (
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Referrer-Policy",
    )
    return {antet: (antet in resp.headers) for antet in lista_antete}


def score_headers(results: dict) -> str:
    """Calculeaza raportul antetelor prezente."""
    prezente = sum(1 for val in results.values() if val)
    return f"{prezente}/{len(results)}"


def check_paths(base: str, paths: list) -> dict:
    """Interogheaza mai multe rute si salveaza codurile HTTP obtinute."""
    rezultate = {}
    baza_slash = f"{base.rstrip('/')}/"
    for cale in paths:
        url_tinta = urljoin(baza_slash, cale.lstrip("/"))
        try:
            rezultate[cale] = get_status(url_tinta)
        except requests.RequestException:
            rezultate[cale] = None
    return rezultate


def fetch_robots(base: str):
    """Preia continutul robots.txt daca exista."""
    try:
        resp = fetch(f"{base.rstrip('/')}/robots.txt")
        resp.raise_for_status()
        return resp.text
    except requests.RequestException:
        return None


def disallowed_paths(robots_text) -> list:
    """Extrage caile marcate cu Disallow din robots.txt."""
    if not robots_text:
        return []

    cai = []
    for linie in robots_text.splitlines():
        fara_comentariu, _, _ = linie.partition("#")
        curat = fara_comentariu.strip()
        if curat.lower().startswith("disallow:"):
            _, _, valoare = curat.partition(":")
            cale = valoare.strip()
            if cale:
                cai.append(cale)
    return cai


def extract_links(html: str) -> list:
    """Colecteaza linkurile href fara duplicate."""
    unice = []
    vazute = set()
    for potrivire in re.finditer(r'href="([^"]+)"', html):
        href = potrivire.group(1)
        if href not in vazute:
            vazute.add(href)
            unice.append(href)
    return unice


def split_links(links: list, domain: str) -> tuple:
    """Imparte legaturile in interne si externe raportat la domeniu."""
    baza = domain if "://" in domain else f"https://{domain}"
    gazda_tinta = (urlparse(baza).hostname or "").lower()
    baza_slash = f"{baza.rstrip('/')}/"

    interne, externe = [], []
    for legatura in links:
        url_complet = urljoin(baza_slash, legatura)
        u = urlparse(url_complet)
        if u.scheme in ("http", "https") and u.hostname:
            if u.hostname.lower() == gazda_tinta:
                interne.append(url_complet)
            else:
                externe.append(url_complet)
    return interne, externe


def resolve(hostname: str) -> str:
    """Obtine IP-ul asociat numelui de gazda."""
    return socket.gethostbyname(hostname)


def cert_days_left(hostname: str) -> int:
    """Determina numarul de zile ramase pana la expirarea certificatului."""
    ctx = ssl.create_default_context()
    with socket.create_connection((hostname, 443), timeout=TIMP_LIMITA) as conexiune:
        with ctx.wrap_socket(conexiune, server_hostname=hostname) as conexiune_tls:
            data_expirare = conexiune_tls.getpeercert()["notAfter"]

    secunde_exp = ssl.cert_time_to_seconds(data_expirare)
    dt_expirare = datetime.fromtimestamp(secunde_exp, tz=timezone.utc)
    dt_acum = datetime.now(timezone.utc)
    return (dt_expirare - dt_acum).days


def redirect_chain(hostname: str) -> list:
    """Urmareste lantul complet de redirectionari de la HTTP."""
    resp = fetch(f"http://{hostname}")
    lant = [{"status": pas.status_code, "url": pas.url} for pas in resp.history]
    lant.append({"status": resp.status_code, "url": resp.url})
    return lant


# --- Exercitiul 49 ---
def save_csv(results: dict):
    """Exporteaza rezultatele verificarilor in fisierul report.csv."""
    cale_csv = FOLDER_CURENT / "report.csv"
    with open(cale_csv, "w", encoding="utf-8", newline="") as fisier:
        scriitor = csv.writer(fisier)
        scriitor.writerow(["path", "status", "checked_at"])
        for cale_relativa, cod_status in results.items():
            scriitor.writerow([cale_relativa, cod_status, datetime.now().isoformat()])
    return cale_csv


# --- Exercitiul 50 ---
def site_report(url: str) -> dict:
    """Genereaza raportul complet al site-ului si il salveaza in report.json."""
    u = urlparse(url)
    schema_valida = u.scheme in ("http", "https")
    gazda_valida = u.hostname == "cybercor.org"
    cale_valida = u.path in ("", "/") and not u.query and not u.fragment

    if not (schema_valida and gazda_valida and cale_valida):
        raise ValueError("URL nepermis")

    resp = fetch(url)
    resp.raise_for_status()

    titlu = get_title(resp.text)
    gazda_finala = urlparse(resp.url).hostname

    try:
        adresa_ip = resolve(gazda_finala)
    except OSError:
        adresa_ip = None

    try:
        redirectionari = redirect_chain(u.hostname)
    except requests.RequestException:
        redirectionari = []

    antete_sec = security_headers(url, response=resp)
    scor_sec = score_headers(antete_sec)

    try:
        zile_cert = cert_days_left(gazda_finala)
    except (OSError, ssl.SSLError, KeyError, ValueError):
        zile_cert = None

    legaturi = extract_links(resp.text)
    interne, externe = split_links(legaturi, resp.url)

    continut_robots = fetch_robots(URL_BAZA)
    cai_interzise = disallowed_paths(continut_robots)

    raport = {
        "url": url,
        "status": resp.status_code,
        "final_url": resp.url,
        "title": titlu,
        "ip": adresa_ip,
        "redirects": redirectionari,
        "security_headers": antete_sec,
        "security_score": scor_sec,
        "certificate_days": zile_cert,
        "internal_links": len(interne),
        "external_links": len(externe),
        "disallowed_paths": cai_interzise,
    }

    cale_json = FOLDER_CURENT / "report.json"
    with open(cale_json, "w", encoding="utf-8") as fisier:
        json.dump(raport, fisier, indent=2, ensure_ascii=False)

    print(resp.status_code)
    print(resp.url)
    print(titlu)
    print(adresa_ip)
    print(redirectionari)
    print(scor_sec)
    print(zile_cert)
    print(len(interne), len(externe))
    print(cai_interzise)

    return raport


# --- Exercitiul 46 ---
if __name__ == "__main__":
    try:
        print(get_status(URL_BAZA))
    except requests.RequestException as err:
        print(err)