"""
Vezbe 2, Zadatak 4 - dvocifren broj na displeju (multipleksiranje, bez drajvera)

Na displeju se prikazuje broj 42. Obe cifre dele iste linije segmenata,
pa se u glavnoj petlji naizmenicno ukljucuju, dovoljno brzo da oko vidi
obe istovremeno.

Koraci (isti kao na slajdu "Multipleksiranje korak po korak"):
  1. iskljuci obe cifre
  2. postavi segmente leve cifre
  3. ukljuci levu cifru i sacekaj
  4. iskljuci obe cifre
  5. postavi segmente desne cifre
  6. ukljuci desnu cifru i sacekaj

Displej je sa ZAJEDNICKOM ANODOM:
  - segment svetli kada je na njegovom pinu logicka NULA,
  - cifra je ukljucena kada je na njenom pinu logicka NULA
    (anodu cifre ukljucuje PNP tranzistor).

Nije potreban nijedan dodatni fajl na plocici.

Pokretanje:
    python -m mpremote run zadatak_04_multipleksiranje_tabela.py
"""

from machine import Pin
import time

BROJ = 42
VREME_CIFRE_MS = 500    # probati 50 ms - vidi se treperenje

# segmenti a, b, c, d, e, f, g
# value=1: na pocetku su svi segmenti ugaseni (zajednicka anoda)
segmenti = [
    Pin("PA10", Pin.OUT, value=1),  # a
    Pin("PA9",  Pin.OUT, value=1),  # b
    Pin("PA8",  Pin.OUT, value=1),  # c
    Pin("PB10", Pin.OUT, value=1),  # d
    Pin("PB5",  Pin.OUT, value=1),  # e
    Pin("PB4",  Pin.OUT, value=1),  # f
    Pin("PB3",  Pin.OUT, value=1),  # g
]

# izbor cifre; value=1: na pocetku su obe cifre iskljucene
cifra_leva = Pin("PB6", Pin.OUT, value=1)
cifra_desna = Pin("PC7", Pin.OUT, value=1)

# Tabela cifara, redosled (a, b, c, d, e, f, g); 1 = segment svetli.
#
#      aaa
#     f   b
#     f   b
#      ggg
#     e   c
#     e   c
#      ddd
CIFRE = (
    (1, 1, 1, 1, 1, 1, 0),  # 0
    (0, 1, 1, 0, 0, 0, 0),  # 1
    (1, 1, 0, 1, 1, 0, 1),  # 2
    (1, 1, 1, 1, 0, 0, 1),  # 3
    (0, 1, 1, 0, 0, 1, 1),  # 4
    (1, 0, 1, 1, 0, 1, 1),  # 5
    (1, 0, 1, 1, 1, 1, 1),  # 6
    (1, 1, 1, 0, 0, 0, 0),  # 7
    (1, 1, 1, 1, 1, 1, 1),  # 8
    (1, 1, 1, 1, 0, 1, 1),  # 9
)


def postavi_segmente(cifra):
    sablon = CIFRE[cifra]
    i = 0
    while i < 7:
        if sablon[i] == 1:
            segmenti[i].value(0)    # zajednicka anoda: 0 = segment svetli
        else:
            segmenti[i].value(1)    # 1 = segment ugasen
        i += 1


leva = BROJ // 10       # 4
desna = BROJ % 10       # 2

while True:
    cifra_leva.value(1)                 # 1. iskljuci obe cifre
    cifra_desna.value(1)                #    (1 = iskljuceno, PNP)
    postavi_segmente(leva)              # 2.
    cifra_leva.value(0)                 # 3. ukljuci levu (0 = ukljuceno)
    time.sleep_ms(VREME_CIFRE_MS)

    cifra_leva.value(1)                 # 4. iskljuci obe cifre
    cifra_desna.value(1)
    postavi_segmente(desna)             # 5.
    cifra_desna.value(0)                # 6. ukljuci desnu
    time.sleep_ms(VREME_CIFRE_MS)
