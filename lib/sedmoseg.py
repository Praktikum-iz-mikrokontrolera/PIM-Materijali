"""
sedmoseg.py - biblioteka za dvocifreni sedmosegmentni displej
=============================================================

Razvojna ploca STM MotherBoard v1.1 + NUCLEO-L476RG, MicroPython.

Displej je sa ZAJEDNICKOM ANODOM:
  - segment svetli kada je na njegovom pinu logicka NULA
    (katoda LED segmenta se spusta na masu),
  - cifra je ukljucena kada je na njenom pinu logicka NULA
    (0 na bazi PNP tranzistora ga otvara, pa anoda cifre dobija napajanje).

Obe inverzije su sakrivene u ovoj biblioteci, pa se spolja radi sa
"normalnom" logikom: cifra 0..9, pozicija LEVA ili DESNA.

Instalacija na plocicu (jednom):
    python -m mpremote mkdir :lib
    python -m mpremote cp lib/sedmoseg.py :lib/sedmoseg.py

Upotreba - jedna cifra:
    import sedmoseg
    displej = sedmoseg.Displej()
    displej.prikazi(sedmoseg.LEVA, 7)

Upotreba - dve cifre (multipleksiranje, u glavnoj petlji):
    while True:
        displej.prikazi_broj(42)       # jedan krug: leva pa desna cifra

ili rucno, korak po korak (kao na slajdu "Multipleksiranje korak po korak"):
    displej.ugasi()                    # 1. iskljuci obe cifre
    displej.postavi_segmente(4)        # 2. segmenti za cifru 4
    displej.ukljuci(sedmoseg.LEVA)     # 3. ukljuci levu cifru
    time.sleep_ms(5)                   #    i sacekaj
    ...                                # isto za desnu cifru
"""

from machine import Pin
import time

# Podrazumevani pinovi na razvojnoj ploci.
# Segmenti, redom a, b, c, d, e, f, g (linije su zajednicke za obe cifre).
PINOVI_SEGMENATA = ("PA10", "PA9", "PA8", "PB10", "PB5", "PB4", "PB3")

# Izbor cifre (baze PNP tranzistora): (leva / SEL1, desna / SEL2).
PINOVI_CIFARA = ("PB6", "PC7")

# Pozicije cifara
LEVA = 0
DESNA = 1

# Tabela cifara, redosled (a, b, c, d, e, f, g); 1 = segment svetli.
# Invertovanje za zajednicku anodu radi se tek pri upisu na pin.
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

# Logicki nivoi na pinovima (zajednicka anoda + PNP tranzistori)
_UKLJUCENO = 0
_ISKLJUCENO = 1


class Displej:
    """Dvocifreni sedmosegmentni displej sa zajednickom anodom."""

    def __init__(self, pinovi_segmenata=PINOVI_SEGMENATA, pinovi_cifara=PINOVI_CIFARA):
        # value=1 odmah pri kreiranju: svi segmenti i obe cifre su ugaseni,
        # pa displej ne "blesne" pri pokretanju programa.
        self.segmenti = [Pin(p, Pin.OUT, value=_ISKLJUCENO) for p in pinovi_segmenata]
        self.cifre = [Pin(p, Pin.OUT, value=_ISKLJUCENO) for p in pinovi_cifara]

    def ugasi(self):
        """Iskljucuje obe cifre."""
        for cifra in self.cifre:
            cifra.value(_ISKLJUCENO)

    def postavi_segmente(self, cifra):
        """Postavlja segmente za cifru 0..9 (ne ukljucuje nijednu poziciju)."""
        if not 0 <= cifra <= 9:
            raise ValueError("cifra mora biti od 0 do 9")
        sablon = CIFRE[cifra]
        for i in range(7):
            self.segmenti[i].value(_UKLJUCENO if sablon[i] else _ISKLJUCENO)

    def ukljuci(self, pozicija):
        """Ukljucuje cifru na poziciji LEVA ili DESNA."""
        self.cifre[pozicija].value(_UKLJUCENO)

    def prikazi(self, pozicija, cifra):
        """Prikazuje jednu cifru na zadatoj poziciji (druga se gasi).

        Cifra ostaje upaljena sve dok se displej ponovo ne promeni.
        """
        self.ugasi()                    # 1. iskljuci obe cifre
        self.postavi_segmente(cifra)    # 2. pripremi segmente
        self.ukljuci(pozicija)          # 3. tek onda ukljuci cifru

    def prikazi_broj(self, broj, vreme_cifre_ms=5):
        """Jedan krug multipleksiranja za broj 0..99.

        Blokira oko 2 * vreme_cifre_ms, pa se poziva iz glavne petlje.
        Na kraju ostaje upaljena desna cifra.
        """
        if not 0 <= broj <= 99:
            raise ValueError("broj mora biti od 0 do 99")
        self.prikazi(LEVA, broj // 10)
        time.sleep_ms(vreme_cifre_ms)
        self.prikazi(DESNA, broj % 10)
        time.sleep_ms(vreme_cifre_ms)
