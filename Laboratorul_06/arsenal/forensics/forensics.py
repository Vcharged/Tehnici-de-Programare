import re
from PIL import Image
from PIL.ExifTags import TAGS


def tip_real(cale):
    cap = open(cale, "rb").read(8)
    if cap.startswith(b"%PDF"):
        return "pdf"
    if cap.startswith(b"\x89PNG"):
        return "png"
    if cap.startswith(b"\xff\xd8"):
        return "jpeg"
    if cap.startswith(b"PK\x03\x04"):
        return "zip/docx"
    return cap.hex()


def extrage_strings(cale):
    date = open(cale, "rb").read()
    return [m.decode() for m in re.findall(rb"[ -~]{4,}", date)]


def dms_la_zecimal(dms, ref):
    val = float(dms[0]) + float(dms[1]) / 60.0 + float(dms[2]) / 3600.0
    return -val if ref in ("S", "W") else val


def citeste_exif(cale):
    exif = Image.open(cale)._getexif() or {}
    for tag_id, val in exif.items():
        print(TAGS.get(tag_id, tag_id), "=", val)
    gps = exif.get(34853)
    if gps:
        lat = dms_la_zecimal(gps[2], gps[1])
        lon = dms_la_zecimal(gps[4], gps[3])
        print("GPS:", lat, lon)


def extrage_zip(cale_sursa, cale_dest="gasit.zip"):
    date = open(cale_sursa, "rb").read()
    i = date.find(b"PK\x03\x04")
    if i != -1:
        open(cale_dest, "wb").write(date[i:])
        print("arhiva extrasa de la octetul", i)


def ascunde_lsb(cale_img, mesaj=b"FLAG{ascuns_in_pixeli}", cale_out="stego.png"):
    img = Image.open(cale_img).convert("RGB")
    px = list(img.getdata())
    biti = "".join(f"{x:08b}" for x in (mesaj + b"\x00"))
    px_nou = []
    idx = 0
    for (r, g, b) in px:
        canale = [r, g, b]
        for c in range(3):
            if idx < len(biti):
                canale[c] = (canale[c] & ~1) | int(biti[idx])
                idx += 1
        px_nou.append(tuple(canale))
    img.putdata(px_nou)
    img.save(cale_out)


def dezvaluie_lsb(cale_stego="stego.png"):
    px = list(Image.open(cale_stego).convert("RGB").getdata())
    biti = "".join(f"{r & 1}{g & 1}{b & 1}" for (r, g, b) in px)
    octeti = bytearray()
    for i in range(0, len(biti), 8):
        oct_str = biti[i:i + 8]
        if len(oct_str) < 8:
            break
        val = int(oct_str, 2)
        if val == 0:
            break
        octeti.append(val)
    return octeti.decode(errors="ignore")


if __name__ == "__main__":
    print(tip_real("probe/foto.jpg"))
    citeste_exif("probe/foto.jpg")
    extrage_zip("probe/ascuns.png")
    ascunde_lsb("probe/foto.jpg")
    print("Dezvaluit:", dezvaluie_lsb("stego.png"))
