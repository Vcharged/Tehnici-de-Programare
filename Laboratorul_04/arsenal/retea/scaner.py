import argparse
import ipaddress
import json
import socket
import time
from concurrent.futures import ThreadPoolExecutor
from arsenal.comun import TIMEOUT

SERVICII = {22: "ssh", 80: "http", 443: "https", 3306: "mysql"}


def scaneaza(gazda, port, t=TIMEOUT):
    """True daca portul e deschis."""
    s = socket.socket()
    s.settimeout(t)
    rez = s.connect_ex((gazda, port))
    s.close()
    return rez == 0


def gazde_vii(retea, port=80):
    vii = []
    for ip in ipaddress.ip_network(retea).hosts():
        if scaneaza(str(ip), port):
            vii.append(str(ip))
    return vii


def identifica(gazda, port):
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((gazda, port))
        s.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = s.recv(1024).decode(errors="ignore")
        s.close()
        return banner.strip().splitlines()[0] if banner else ""
    except Exception:
        return ""


def main():
    p = argparse.ArgumentParser(description="Scaner concurent de porturi")
    p.add_argument("gazda")
    p.add_argument("--porturi", type=int, nargs=2, default=[1, 1024])
    a = p.parse_args()

    gazda = a.gazda
    porturi_range = range(a.porturi[0], a.porturi[1] + 1)

    def scaneaza_port(port):
        return port if scaneaza(gazda, port, t=TIMEOUT) else None

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=200) as ex:
        rez = ex.map(scaneaza_port, porturi_range)
        deschise = [p for p in rez if p is not None]
    durata = round(time.time() - t0, 1)
    print(deschise, "in", durata, "s")

    for port in deschise:
        print(port, SERVICII.get(port, "?"), identifica(gazda, port))

    fisa = {
        "gazda": gazda,
        "porturi": deschise,
        "servicii": {str(p): SERVICII.get(p, "?") for p in deschise},
    }
    with open("arsenal/retea/fisa.json", "w", encoding="utf-8") as f:
        json.dump(fisa, f, indent=2)
    print("fisa salvata:", fisa)


if __name__ == "__main__":
    main()
