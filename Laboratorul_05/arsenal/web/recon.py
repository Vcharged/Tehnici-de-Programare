import argparse
import json
import re
from arsenal.web.client import cere


def main():
    p = argparse.ArgumentParser(description="Recon web")
    p.add_argument("tinta")
    p.add_argument("--wordlist", default=None)
    a = p.parse_args()

    tinta = a.tinta.rstrip("/")
    r = cere(tinta)
    print("cod:", r.status_code)
    print("Server:", r.headers.get("Server"))
    print("X-Powered-By:", r.headers.get("X-Powered-By"))

    # A2. robots.txt
    r_rob = cere(tinta + "/robots.txt")
    if r_rob.status_code == 200:
        print(r_rob.text)
        for linie in r_rob.text.splitlines():
            if "Disallow:" in linie:
                print("Disallow:", linie.strip())

    # A3. Descoperitor de directoare
    if a.wordlist:
        with open(a.wordlist, encoding="utf-8") as f:
            cuvinte = [ln.strip() for ln in f if ln.strip()]
    else:
        cuvinte = ["admin", "login", "backup", "config", "test", "uploads", "phpmyadmin"]

    gasite = []
    for c in cuvinte:
        rc = cere(tinta + "/" + c)
        if rc.status_code == 200:
            gasite.append(c)
        elif rc.status_code == 403:
            print("interzis (interesant):", c)
    print("gasite:", gasite)

    # A4. Extragere linkuri
    r_home = cere(tinta + "/")
    linkuri = re.findall(r'href="([^"]+)"', r_home.text)
    print("linkuri unice:", set(linkuri))

    # A7. Fisa JSON
    fisa = {
        "tinta": tinta,
        "server": r.headers.get("Server"),
        "directoare": gasite,
    }
    with open("arsenal/web/fisa.json", "w", encoding="utf-8") as out:
        json.dump(fisa, out, indent=2)
    print("fisa salvata:", fisa)


if __name__ == "__main__":
    main()
