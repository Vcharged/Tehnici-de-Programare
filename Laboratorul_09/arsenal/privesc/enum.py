import argparse
import json
import os

GTFO = {
    "find", "vim.basic", "vim", "nmap", "cp",
    "bash", "less", "awk", "python3", "perl"
}


def citeste_linii(cale):
    with open(cale, encoding="utf-8") as f:
        return [
            ln.strip()
            for ln in f
            if ln.strip() and not ln.strip().startswith("#")
        ]


def nume(cale):
    return cale.rsplit("/", 1)[-1]


def suid_constatari(cale):
    cai_unice = sorted(set(citeste_linii(cale)))
    return [
        {
            "cale": c,
            "nume": nume(c),
            "risc": "mare" if nume(c) in GTFO else "normal",
        }
        for c in cai_unice
    ]


def sudo_constatari(cale):
    out = []
    for ln in citeste_linii(cale):
        user, drept = ln.split(":", 1)
        user, drept = user.strip(), drept.strip()
        out.append({
            "user": user,
            "drept": drept,
            "risc": "mare" if "NOPASSWD" in drept else "normal",
        })
    return out


def cron_constatari(cale):
    out = []
    for ln in citeste_linii(cale):
        campuri = ln.split()
        if len(campuri) >= 7:
            user = campuri[5]
            comanda = " ".join(campuri[6:])
            out.append({
                "user": user,
                "comanda": comanda,
                "risc": "normal",
            })
    return out


def enumereaza(d):
    return {
        "suid": suid_constatari(os.path.join(d, "suid.txt")),
        "sudo": sudo_constatari(os.path.join(d, "sudo.txt")),
        "cron": cron_constatari(os.path.join(d, "crontab.txt")),
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("capturi")
    p.add_argument("--json", action="store_true")
    p.add_argument("--risc", default=None)
    a = p.parse_args()

    raport = enumereaza(a.capturi)
    if a.risc:
        raport = {
            cat: [c for c in lista if c.get("risc") == a.risc]
            for cat, lista in raport.items()
        }

    if a.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    for categorie, lista in raport.items():
        mari = [c for c in lista if c.get("risc") == "mare"]
        print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")

    utilizatori = sorted(
        {c["user"] for c in raport["sudo"]} | {c["user"] for c in raport["cron"]}
    )
    print("utilizatori implicati:", ", ".join(utilizatori))

    cale_out = os.path.join("arsenal", "privesc", "enum.json")
    with open(cale_out, "w", encoding="utf-8") as f:
        json.dump(raport, f, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()
