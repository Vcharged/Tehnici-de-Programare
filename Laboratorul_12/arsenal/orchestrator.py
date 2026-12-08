import argparse
import json
from arsenal.unelte.amprenta import Amprenta
from arsenal.unelte.codare import Codare
from arsenal.unelte.lungime import Lungime


def ruleaza_tot(tinta):
    unelte = [Amprenta(tinta), Codare(tinta), Lungime(tinta)]
    raport = {}
    for u in unelte:
        try:
            raport[u.nume] = u.ruleaza()
        except Exception as e:
            raport[u.nume] = f"eroare: {e}"
    return raport


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tinta")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    raport = ruleaza_tot(a.tinta)
    if a.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    for nume_u, rez in raport.items():
        print(f"{nume_u}: {rez}")


if __name__ == "__main__":
    main()
