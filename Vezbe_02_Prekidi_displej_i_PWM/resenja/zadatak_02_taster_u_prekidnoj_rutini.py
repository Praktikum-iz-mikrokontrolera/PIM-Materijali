"""
Vezbe 2, Zadatak 2 - taster u prekidnoj rutini

Zelena LED dioda na Nucleo plocici treperi u intervalima od 500 ms.
Svakim pritiskom plavog tastera SW1, preko prekidne rutine, menja se
stanje plave LED diode na razvojnoj ploci.

Prekidna rutina samo postavlja zastavicu (flag). Glavna petlja potvrdjuje
pritisak (debouncing) i istovremeno, bez blokiranja, odrzava treperenje
zelene diode pomocu time.ticks_ms().

Pokretanje:
    python -m mpremote run zadatak_02_taster_u_prekidnoj_rutini.py
"""

from machine import Pin
import time

PIN_ZELENA = "PA5"      # zelena LED na Nucleo plocici
PIN_PLAVA = "PB15"      # plava LED na razvojnoj ploci
PIN_TASTER = "PC13"     # plavi taster na Nucleo plocici, pritisnut = 0
DEBOUNCE_MS = 20
PERIODA_MS = 500        # pola sekunde ukljucena, pola sekunde iskljucena

zelena = Pin(PIN_ZELENA, Pin.OUT, value=0)
plava = Pin(PIN_PLAVA, Pin.OUT, value=0)
taster = Pin(PIN_TASTER, Pin.IN)

flag = False


def prekidna_rutina(pin):
    global flag
    flag = True                     # rutina samo registruje dogadjaj


taster.irq(trigger=Pin.IRQ_FALLING, handler=prekidna_rutina)

poslednji_treptaj = time.ticks_ms()

while True:
    # 1) obrada pritiska - proverava se svake milisekunde, ne svakih 500
    if flag:
        time.sleep_ms(DEBOUNCE_MS)  # odskoci za to vreme ponovo postave flag...
        flag = False                # ...pa se brise TEK POSLE cekanja
        if taster.value() == 0:     # i dalje pritisnut -> pravi pritisak
            plava.value(not plava.value())

    # 2) treperenje bez blokiranja petlje
    if time.ticks_diff(time.ticks_ms(), poslednji_treptaj) >= PERIODA_MS:
        zelena.value(not zelena.value())
        poslednji_treptaj = time.ticks_add(poslednji_treptaj, PERIODA_MS)

    time.sleep_ms(1)
