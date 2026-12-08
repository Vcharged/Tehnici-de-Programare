import sys
import requests

PLATFORME = {
    "GitHub": "https://github.com/{}",
    "Reddit": "https://www.reddit.com/user/{}",
    "GitLab": "https://gitlab.com/{}",
    "DEV.to": "https://dev.to/{}",
    "Keybase": "https://keybase.io/{}",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
}


def verifica_utilizator(nume: str) -> int:
    gasite = 0
    for retea, sablon in PLATFORME.items():
        url = sablon.format(nume)
        try:
            r = requests.get(
                url,
                timeout=10,
                headers={"User-Agent": "curs-osint"},
            )
            if r.status_code == 200:
                stare = "EXISTA"
                gasite += 1
            else:
                stare = f"nu ({r.status_code})"
        except Exception as e:
            stare = f"eroare: {e}"
        print(f"{retea:12} {url} -> {stare}")
    return gasite


def main():
    if len(sys.argv) != 2:
        print("utilizare: python osint/utilizator.py <username>")
        sys.exit(1)

    nume = sys.argv[1]
    total_gasite = verifica_utilizator(nume)
    print(f"\nTotal platforme cu raspuns 200 (EXISTA): {total_gasite} / {len(PLATFORME)}")


if __name__ == "__main__":
    main()
