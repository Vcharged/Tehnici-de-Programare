import sys
from PIL import Image
from PIL.ExifTags import TAGS


def dms_la_zecimal(dms, ref: str) -> float:
    val = float(dms[0]) + float(dms[1]) / 60.0 + float(dms[2]) / 3600.0
    return -val if ref in ("S", "W") else val


def analizeaza_imagine(cale: str):
    img = Image.open(cale)
    exif = img._getexif() or {}
    if not exif:
        print("Nu exista metadate EXIF in imagine.")
        return

    for tag, val in exif.items():
        nume_tag = TAGS.get(tag, tag)
        print(f"{nume_tag} = {val}")

    gps = exif.get(34853)
    if gps and 1 in gps and 2 in gps and 3 in gps and 4 in gps:
        lat = dms_la_zecimal(gps[2], gps[1])
        lon = dms_la_zecimal(gps[4], gps[3])
        print(f"Coordonate GPS (zecimal): {lat:.6f}, {lon:.6f}")
        print(f"Link harta: https://www.openstreetmap.org/?mlat={lat:.6f}&mlon={lon:.6f}#map=15/{lat:.6f}/{lon:.6f}")


def analizeaza_pdf(cale: str):
    try:
        from pypdf import PdfReader
        reader = PdfReader(cale)
        meta = reader.metadata or {}
        for k, v in meta.items():
            print(f"{k} = {v}")
    except ImportError:
        print("Biblioteca pypdf nu este instalata (pip install pypdf).")


def main():
    if len(sys.argv) != 2:
        print("utilizare: python osint/meta.py <fisier_imagine_sau_pdf>")
        sys.exit(1)

    cale = sys.argv[1]
    if cale.lower().endswith(".pdf"):
        analizeaza_pdf(cale)
    else:
        analizeaza_imagine(cale)


if __name__ == "__main__":
    main()
