import sqlite3


def demonstratie_interogare_parametrizata(intrare_utilizator: str) -> list:
    """Demonstreaza separarea comenzii SQL de datele furnizate de utilizator."""
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE utilizatori(nume TEXT, rol TEXT)")
    db.execute("INSERT INTO utilizatori VALUES ('ana', 'user')")

    # Interogare parametrizata: intrarea este tratata strict ca valoare literala
    interogare = "SELECT nume, rol FROM utilizatori WHERE nume = ?"
    return db.execute(interogare, (intrare_utilizator,)).fetchall()


if __name__ == "__main__":
    print("Cautare valida ('ana'):", demonstratie_interogare_parametrizata("ana"))
    print("Cautare malitioasa blocata:", demonstratie_interogare_parametrizata("<intrare_nesigura>"))
