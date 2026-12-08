import argparse
import json
from arsenal.web.client import cere


def analizeaza_configurare(tinta: str) -> dict:
    """Evalueaza antetele HTTP expuse de server (concept defensiv)."""
    tinta = tinta.rstrip("/")
    r = cere(tinta)
    return {
        "tinta": tinta,
        "status": r.status_code,
        "server": r.headers.get("Server"),
        "powered_by": r.headers.get("X-Powered-By"),
        "recomandare": "Ascunderea versiunilor software din antetele HTTP si restrictionarea accesului la resurse interne.",
    }


def main():
    p = argparse.ArgumentParser(description="Audit configurare antete HTTP")
    p.add_argument("tinta", help="URL-ul tintei permise (ex: http://example.com)")
    a = p.parse_args()

    fisa = analizeaza_configurare(a.tinta)
    with open("arsenal/web/fisa.json", "w", encoding="utf-8") as out:
        json.dump(fisa, out, indent=2, ensure_ascii=False)
    print("Fisa salvata:", fisa)


if __name__ == "__main__":
    main()
