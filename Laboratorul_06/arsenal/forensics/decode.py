import argparse
import base64
import hashlib
import json
import re
from urllib.parse import unquote


def citibil(b: bytes) -> bool:
    return len(b) > 0 and all((32 <= c < 127) or c in (9, 10, 13) for c in b)


def ghici_strat(s: str) -> str:
    s = s.strip()
    if not s:
        return "necunoscut"
    if re.search(r"%[0-9a-fA-F]{2}", s):
        return "url"
    if len(s) % 2 == 0 and re.fullmatch(r"[0-9a-fA-F]+", s):
        return "hex"
    if len(s) % 4 == 0 and re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", s):
        return "base64"
    return "necunoscut"


def desfa(s: str):
    strat = ghici_strat(s)
    try:
        if strat == "url":
            return strat, unquote(s).encode()
        if strat == "hex":
            return strat, bytes.fromhex(s)
        if strat == "base64":
            return strat, base64.b64decode(s)
    except Exception:
        return "necunoscut", s.encode()
    return strat, s.encode()


def desfa_straturi(s: str, max_pasi: int = 8):
    istoric = []
    val = s.strip()
    for _ in range(max_pasi):
        strat, b = desfa(val)
        if strat == "necunoscut":
            break
        istoric.append(strat)
        try:
            urmator = b.decode()
        except UnicodeDecodeError:
            return " -> ".join(istoric), b.hex()
        if ghici_strat(urmator) == "necunoscut" and citibil(b):
            return " -> ".join(istoric), urmator
        val = urmator
    return (" -> ".join(istoric) if istoric else "necunoscut"), val


def sparge_xor(date: bytes):
    rezultate = []
    for k in range(256):
        clar = bytes(b ^ k for b in date)
        if citibil(clar):
            rezultate.append((k, clar.decode()))
    return rezultate


def sparge_hash(tinta: str, cale_wordlist: str = "probe/wordlist.txt"):
    tinta = tinta.strip().lower()
    algoritmi = {32: hashlib.md5, 40: hashlib.sha1, 64: hashlib.sha256}
    fn = algoritmi.get(len(tinta))
    if not fn:
        return None
    with open(cale_wordlist, encoding="latin1") as f:
        for cuv in f:
            cuv = cuv.strip()
            if fn(cuv.encode()).hexdigest() == tinta:
                return cuv
    return None


def main():
    p = argparse.ArgumentParser(description="Decoder universal")
    p.add_argument("intrare")
    p.add_argument("--fisier", action="store_true")
    p.add_argument("--xor", action="store_true")
    p.add_argument("--hash", action="store_true")
    p.add_argument("--wordlist", default="probe/wordlist.txt")
    a = p.parse_args()

    if a.xor:
        date = open(a.intrare, "rb").read()
        gasite = sparge_xor(date)
        k, txt = gasite[0] if gasite else (None, None)
        fisa = {"strat": f"xor (cheie={k})", "rezultat": txt}
    elif a.hash:
        tinta = open(a.intrare, encoding="utf-8").readline().strip() if a.fisier else a.intrare
        parola = sparge_hash(tinta, a.wordlist)
        fisa = {"strat": f"hash ({len(tinta)})", "rezultat": parola}
    else:
        text = open(a.intrare, "rb").read().decode(errors="ignore") if a.fisier else a.intrare
        strat, rezultat = desfa_straturi(text)
        fisa = {"strat": strat, "rezultat": rezultat}

    with open("arsenal/forensics/fisa.json", "w", encoding="utf-8") as out:
        json.dump(fisa, out, indent=2)
    print("fisa salvata:", fisa)


if __name__ == "__main__":
    main()
