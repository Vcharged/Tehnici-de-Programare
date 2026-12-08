import argparse
from dataclasses import dataclass, asdict
import json
import os

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")
SUSPECTE_ID = {4625, 1102, 7045}
EXPLICATII_ID = {
    4625: "brute force / logon esuat",
    1102: "jurnal de audit sters",
    7045: "serviciu nou instalat",
}


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        return any(zona in self.cale for zona in CAI_SUSPECTE)


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        return self.id in SUSPECTE_ID or self.nivel == "critical"

    def explica(self):
        return EXPLICATII_ID.get(self.id, "eveniment critic")


def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Proces(**d) for d in json.load(f)]


def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]


@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        return cls(procese_din_json(cale))

    def __len__(self):
        return len(self.procese)

    def suspecte(self):
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        rez = {}
        for p in self.procese:
            rez.setdefault(p.user, []).append(p.nume)
        return rez

    def scor(self, evenimente=None):
        alarme = sum(1 for e in (evenimente or []) if e.e_suspect())
        return len(self.suspecte()) + alarme


def main():
    p = argparse.ArgumentParser()
    p.add_argument("capturi")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    inv = Inventar.din_json(os.path.join(a.capturi, "procese.json"))
    ev = evenimente_din_json(os.path.join(a.capturi, "evenimente.json"))
    alarma = [e for e in ev if e.e_suspect()]

    if a.json:
        raport = {
            "procese_suspecte": [asdict(proc) for proc in inv.suspecte()],
            "evenimente_alarma": [asdict(e) for e in alarma],
            "scor": inv.scor(ev),
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    print(f"Procese: {len(inv)} suspecte: {len(inv.suspecte())}")
    for proc in inv.suspecte():
        print(f"  [{proc.pid}] {proc.nume} ({proc.user}) {proc.cale}")

    print(f"Evenimente: {len(ev)} alarma: {len(alarma)}")
    for e in alarma:
        print(f"  {e.id} [{e.nivel}] {e.cont}: {e.mesaj}")


if __name__ == "__main__":
    main()
