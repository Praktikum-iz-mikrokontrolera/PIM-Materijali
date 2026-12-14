"""
Vezbe 2, Zadatak 3 - jedna cifra na displeju (bez biblioteke, tabela cifara)

Na levoj poziciji displeja prikazuje se cifra 0..9. Svaki pritisak
plavog tastera (prekid) uvecava cifru za jedan; posle 9 ide 0.

Prekidna rutina samo postavlja zastavicu. Brojanje i osvezavanje
displeja rade se u glavnoj petlji.

Displej je sa ZAJEDNICKOM ANODOM:
  - segment svetli kada je na njegovom pinu logicka NULA
    (katoda LED segmenta se spusta na masu),
  - cifra je ukljucena kada je na njenom pinu logicka NULA
    (0 na bazi PNP tranzistora ga otvara, pa anoda cifre dobija napajanje).

Nije potreban nijedan dodatni fajl na plocici.

Pokretanje:
    python -m mpremote run zadatak_03_jedna_cifra_tabela.py
"""

from machine import Pin
import time

PIN_TASTER = "PC13"     # plavi taster na Nucleo plocici; pritisnut = 0, pusten = 1
DEBOUNCE_MS = 20        # vreme cekanja da se smire odskoci kontakta tastera

# Pinovi segmenata, redom a, b, c, d, e, f, g (isti redosled kao u tabeli CIFRE).
# value=1 odmah pri kreiranju: kod zajednicke anode 1 znaci ugasen segment,
# pa displej ne "blesne" pri pokretanju programa.
segmenti = [
    Pin("PA10", Pin.OUT, value=1),  # a - gornji
    Pin("PA9",  Pin.OUT, value=1),  # b - gornji desni
    Pin("PA8",  Pin.OUT, value=1),  # c - donji desni
    Pin("PB10", Pin.OUT, value=1),  # d - donji
    Pin("PB5",  Pin.OUT, value=1),  # e - donji levi
    Pin("PB4",  Pin.OUT, value=1),  # f - gornji levi
    Pin("PB3",  Pin.OUT, value=1),  # g - srednji
]

# Pinovi za izbor cifre (baze PNP tranzistora).
# value=1: tranzistor zatvoren, cifra iskljucena na pocetku.
cifra_leva = Pin("PB6", Pin.OUT, value=1)
cifra_desna = Pin("PC7", Pin.OUT, value=1)   # ne koristi se, ali se drzi iskljucenom

# Tabela cifara: za svaku cifru 0..9 po jedna sedmorka (a, b, c, d, e, f, g).
# Ovde je 1 = segment svetli (logicki opis); invertovanje za zajednicku
# anodu radi se tek u funkciji prikazi_levu_cifru.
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


def prikazi_levu_cifru(cifra):
    """Prikazuje cifru (0..9) na levoj poziciji displeja."""
    # 1. Iskljuci obe cifre pre promene segmenata, da se tokom
    #    prepisivanja ne vidi mesavina stare i nove cifre.
    cifra_leva.value(1)
    cifra_desna.value(1)

    # 2. Procitaj sablon iz tabele i postavi svaki od 7 segmenata.
    sablon = CIFRE[cifra]
    i = 0
    while i < 7:
        if sablon[i] == 1:
            segmenti[i].value(0)    # segment treba da svetli -> 0 (zajednicka anoda)
        else:
            segmenti[i].value(1)    # segment treba da bude ugasen -> 1
        i += 1

    # 3. Tek kada su segmenti spremni, ukljuci levu cifru
    #    (0 otvara PNP tranzistor i dovodi napajanje na anodu).
    cifra_leva.value(0)


# Taster kao ulaz (na Nucleo plocici vec ima spoljni pull-up otpornik).
taster = Pin(PIN_TASTER, Pin.IN)

# Zastavica koju postavlja prekid, a cita i brise glavna petlja.
flag = False


def prekidna_rutina(pin):
    # Prekidna rutina mora biti sto kraca: ne cekamo, ne crtamo,
    # samo javljamo glavnoj petlji da se desio padajuci front.
    global flag
    flag = True


# Prekid na padajucu ivicu (1 -> 0), tj. u trenutku pritiska tastera.
taster.irq(trigger=Pin.IRQ_FALLING, handler=prekidna_rutina)

# Pocetno stanje: na displeju je 0.
cifra = 0
prikazi_levu_cifru(cifra)

while True:
    if flag:
        # Odskoci kontakta mogu izazvati jos nekoliko prekida u ovih 20 ms;
        # svi oni samo ponovo postave flag...
        time.sleep_ms(DEBOUNCE_MS)
        # ...pa zastavicu brisemo tek POSLE cekanja, cime ih sve ignorisemo.
        flag = False
        # Ako je taster i dalje pritisnut (0), pritisak je stvaran, a ne smetnja.
        if taster.value() == 0:
            cifra = (cifra + 1) % 10    # 0,1,...,9 pa ponovo 0
            prikazi_levu_cifru(cifra)   # osvezavanje displeja samo u glavnoj petlji
    time.sleep_ms(1)    # kratka pauza da petlja ne trosi procesor bez potrebe
