import hashlib
import os

MAGIC = {
    b"\x89PNG": "PNG",
    b"%PDF": "PDF",
    b"PK\x03\x04": "ZIP",
}


# Greseala 1 reparata: return "necunoscut" este DUPA bucla for, nu inauntru
def tip(head: bytes) -> str:
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"


# Greseala 2 & 3 reparate: deschidere in mod binar ("rb") cu with si hexdigest()[:16] (nu [:8])
def amprenta_fisier(cale: str) -> dict:
    with open(cale, "rb") as f:
        date = f.read()
    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


def scaneaza(folder: str) -> list[dict]:
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez
