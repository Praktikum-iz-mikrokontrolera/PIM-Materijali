"""
Vezbe 1, Zadatak 3 - promena stanja diode (polling)

Svaki pritisak plavog tastera menja stanje LED diode. Pin se ocitava
u glavnoj petlji i trazi se OPADAJUCA IVICA: prethodno ocitavanje 1,
novo ocitavanje 0.

Napomena: ponekad jedan pritisak promeni diodu dva ili tri puta.
To je posledica odskoka kontakta (bouncing) - resava se na Vezbama 2
(Zadatak 1, debouncing).

Pokretanje:
    python -m mpremote run zadatak_03_promena_stanja_diode_polling.py
"""

from machine import Pin
import time

PIN_LED = "PA5"         # zelena LED (LD2) na Nucleo plocici
PIN_TASTER = "PC13"     # plavi taster (B1) na Nucleo plocici, pritisnut = 0

led = Pin(PIN_LED, Pin.OUT, value=0)
taster = Pin(PIN_TASTER, Pin.IN)

prethodno = taster.value()      # stanje tastera u prethodnoj iteraciji

while True:
    trenutno = taster.value()

    if prethodno == 1 and trenutno == 0:    # opadajuca ivica = pritisak
        led.value(not led.value())

    prethodno = trenutno
    time.sleep_ms(10)
