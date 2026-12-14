"""
Vezbe 2, Zadatak 5 - upravljanje intenzitetom svetlosti LED diode pomocu PWM-a

Zelena dioda na Nucleo plocici svetli preko SOFTVERSKOG PWM-a: glavna
petlja sama pali i gasi diodu u svakoj periodi. Svaki pritisak plavog
tastera povecava faktor ispune za 25 %: 0 -> 25 -> 50 -> 75 -> 100 -> 0 ...

Prekidna rutina samo postavlja zastavicu, a glavna petlja potvrdi
pritisak i promeni faktor ispune.

Pokretanje:
    python -m mpremote run zadatak_05_PWM_intenzitet_LED.py
"""

from machine import Pin
import time

PIN_LED = "PA5"         # zelena LED na Nucleo plocici
PIN_TASTER = "PC13"     # plavi taster na Nucleo plocici, pritisnut = 0
DEBOUNCE_MS = 20
KORAK = 25              # za koliko procenata se povecava faktor ispune
PERIODA_US = 1000       # perioda PWM-a: 1 ms = 1 kHz (krace od 10 ms -> nema treperenja)

led = Pin(PIN_LED, Pin.OUT, value=0)
taster = Pin(PIN_TASTER, Pin.IN)

flag = False


def prekidna_rutina(pin):
    global flag
    flag = True                     # rutina samo registruje dogadjaj


taster.irq(trigger=Pin.IRQ_FALLING, handler=prekidna_rutina)

ispuna = 0                          # faktor ispune u procentima
upaljeno_us = 0                     # koliko je dioda upaljena u jednoj periodi
ugaseno_us = PERIODA_US             # koliko je ugasena

while True:
    # --- obrada pritiska ---
    if flag:
        time.sleep_ms(DEBOUNCE_MS)  # odskoci za to vreme ponovo postave flag...
        flag = False                # ...pa se brise tek posle cekanja
        if taster.value() == 0:     # i dalje pritisnut -> pravi pritisak
            ispuna += KORAK
            if ispuna > 100:
                ispuna = 0
            # ispuna je u procentima, a perioda u mikrosekundama -> celobrojno deljenje
            upaljeno_us = PERIODA_US * ispuna // 100
            ugaseno_us = PERIODA_US - upaljeno_us
            print("faktor ispune:", ispuna, "%")

    # --- jedna perioda softverskog PWM-a ---
    if upaljeno_us > 0:             # kod 0 % dioda se uopste ne pali
        led.value(1)
        time.sleep_us(upaljeno_us)
    if ugaseno_us > 0:              # kod 100 % dioda se uopste ne gasi
        led.value(0)
        time.sleep_us(ugaseno_us)
