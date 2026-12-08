import argparse
import json
import sys
import whois
import dns.resolver
import requests


def info_whois(domeniu: str) -> dict:
    """Intoarce registrar, data crearii, servere de nume."""
    try:
        d = whois.whois(domeniu)
        return {
            "registrar": d.registrar,
            "creat": str(d.creation_date),
            "servere_nume": d.name_servers,
        }
    except Exception as e:
        return {"eroare": str(e)}


def inregistrari_dns(domeniu: str) -> list[str]:
    """Intoarce o lista de linii 'TIP valoare' pentru A, MX, NS, TXT."""
    rezultat = []
    for tip in ["A", "MX", "NS", "TXT"]:
        try:
            for r in dns.resolver.resolve(domeniu, tip):
                rezultat.append(f"{tip} {r.to_text()}")
        except Exception:
            pass
    return rezultat


def subdomenii_ct(domeniu: str) -> set[str]:
    """Intoarce un set de subdomenii din Certificate Transparency (crt.sh)."""
    url = f"https://crt.sh/?q=%25.{domeniu}&output=json"
    vazute = set()
    try:
        r = requests.get(url, timeout=25, headers={"User-Agent": "curs-osint"})
        for row in r.json():
            for nume in row.get("name_value", "").split():
                vazute.add(nume)
    except Exception:
        print("niciun rezultat de la CT", file=sys.stderr)
    return vazute


def main():
    p = argparse.ArgumentParser(description="Colector pasiv de domeniu (WHOIS, DNS, CT)")
    p.add_argument("domeniu", help="Domeniul tinta (ex: example.com)")
    p.add_argument("--json", action="store_true", help="Salveaza/afiseaza raportul in format JSON")
    a = p.parse_args()

    w = info_whois(a.domeniu)
    dns_list = inregistrari_dns(a.domeniu)
    subs = sorted(subdomenii_ct(a.domeniu))

    if a.json:
        raport = {
            "domeniu": a.domeniu,
            "whois": w,
            "dns": dns_list,
            "subdomenii": subs,
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    print("=== RAPORT RECON PASIV:", a.domeniu, "===")
    print("\n[WHOIS]")
    for k, v in w.items():
        print(f"  {k}: {v}")

    print("\n[DNS]")
    for linie in dns_list:
        print(f"  {linie}")

    print(f"\n[SUBDOMENII] ({len(subs)} gasite)")
    for s in subs:
        print(f"  {s}")


if __name__ == "__main__":
    main()
