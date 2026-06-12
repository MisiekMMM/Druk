from enumeratory import *
import textwrap

def wyczysc_ekran():
    print("\x1bc", end="")

def ustaw_wymiary_okna(y, x):
    print(f"\033[8;{y};{x}t")
    
def zmien_kolor_tla(kolor: Kolor = Kolor.CZARNY):
    wyczysc_ekran()
    print(f"\033[48;5;{kolor.value}m", end="")
    print("\033[2J\033[H", end="")

def nowa_linia():
    print("\n", end="")

def __get_druk(tekst: str, kolor: Kolor = Kolor.BIALY, kolorTla: Kolor = Kolor.CZARNY, styl: StylTekstu = StylTekstu.ZWYKLY):
    stylStr = f"{str(styl.value)}"
    kolorStr = f"38;5;{kolor.value}"
    kolorTlaStr = f"48;5;{kolorTla.value}"
    
    return f"\033[{stylStr}m\033[{kolorStr}m\033[{kolorTlaStr}m{tekst}\033[0m"

def drukuj(tekst: str, kolor: Kolor = Kolor.BIALY, kolorTla: Kolor = Kolor.CZARNY, styl: StylTekstu = StylTekstu.ZWYKLY):
    print(__get_druk(tekst, kolor, kolorTla, styl), end="")

def drukuj_xy(
        x: int,
        y: int,
        tekst: str,
        kolor: Kolor = Kolor.BIALY,
        kolor_tla: Kolor = Kolor.CZARNY,
        styl: StylTekstu = StylTekstu.ZWYKLY
        ):
    druk = __get_druk(tekst, kolor, kolor_tla, styl)
    
    print("\033[s", end="")
    
    print(f"\033[{y};{x}H{druk}", end="")
    
    print("\033[u", end="")

def zawijaj_tekst(
        tekst: str,
        szerokosc: int,
        kolor: Kolor = Kolor.BIALY,
        kolor_tla: Kolor = Kolor.CZARNY,
        styl: StylTekstu = StylTekstu.ZWYKLY
        ) -> list[str]:
    
    linie = textwrap.wrap(
        tekst,
        width=szerokosc,
        replace_whitespace=False,
        drop_whitespace=False
    )
    
    return linie

def drukuj_xy_zawijanie(
        x: int,
        y: int,
        tekst: str,
        szerokosc: int,
        kolor: Kolor = Kolor.BIALY,
        kolor_tla: Kolor = Kolor.CZARNY,
        styl: StylTekstu = StylTekstu.ZWYKLY
        ):

    linie = zawijaj_tekst(tekst, szerokosc, kolor, kolor_tla, styl)
    
    print("\033[s", end="")

    for i, linia in enumerate(linie):
        druk = __get_druk(linia, kolor, kolor_tla, styl)
        print(f"\033[{y + i};{x}H{druk}", end="")

    print("\033[u", end="")

def drukuj_linie_w_pionie(wysokosc_linii: int, x_linii: int):
    for i in range(1,wysokosc_linii):
            drukuj_xy(x_linii, i, SpecjalneZnaki.PIONOWA_LINIA_PODWOJNA.value)

def drukuj_linie_w_poziomie(szerokosc_linii: int, y_linii: int):
    drukuj_xy(1, y_linii, SpecjalneZnaki.POZIOMA_LINIA_PODWOJNA.value * szerokosc_linii)

def wysrodkuj_tekst(tekst: str, miejsce: int, znak_zapelniacz: str):
    return tekst.center(miejsce, znak_zapelniacz)

def drukuj_prostokat(
    x: int,
    y: int,
    szerokosc: int,
    wysokosc: int,
    tekst: str = "",
    kolor_tekstu: Kolor = Kolor.BIALY,
    kolor_ramki: Kolor = Kolor.BIALY,
    kolor_tla: Kolor = Kolor.CZARNY,
    styl_tekstu: StylTekstu = StylTekstu.ZWYKLY,
    styl_ramki: StylTekstu = StylTekstu.ZWYKLY,
    znak_lini_poz: str = SpecjalneZnaki.POZIOMA_LINIA_PODWOJNA.value,
    znak_lini_pion: str = SpecjalneZnaki.PIONOWA_LINIA_PODWOJNA.value,
    znak_naroznik_lewy_dolny:str = SpecjalneZnaki.NAROZNIK_LEWY_DOLNY.value,
    znak_naroznik_prawy_dolny:str = SpecjalneZnaki.NAROZNIK_PRAWY_DOLNY.value,
    znak_naroznik_lewy_gorny:str = SpecjalneZnaki.NAROZNIK_LEWY_GORNY.value,
    znak_naroznik_prawy_gorny:str = SpecjalneZnaki.NAROZNIK_PRAWY_GORNY.value):
    
    drukuj_xy(x, y, f"{znak_naroznik_lewy_gorny}{znak_lini_poz * (szerokosc - 2)}{znak_naroznik_prawy_gorny}", kolor_tla=kolor_tla, kolor=kolor_ramki, styl=styl_ramki)
    
    for wys in range(1, wysokosc + 1):
        drukuj_xy(x, y + wys, f"{znak_lini_pion}{" " * (szerokosc - 2)}{znak_lini_pion}", kolor_ramki, kolor_tla, styl_ramki)
    
    drukuj_xy(x, y + wysokosc, f"{znak_naroznik_lewy_dolny}{znak_lini_poz * (szerokosc - 2)}{znak_naroznik_prawy_dolny}", kolor_ramki, kolor_tla, styl_ramki)

    if tekst != "":
        linie = zawijaj_tekst(tekst, szerokosc - 2)
        for i in range(len(linie)):
            drukuj_xy(x + 1, y + 1 + i, linie[i], kolor_tekstu, kolor_tla, styl_tekstu)