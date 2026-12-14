"""
Vezbe 1, Zadatak 1 - treperenje LED diode

Zelena LED dioda LD2 na Nucleo plocici ukljucuje se i iskljucuje sa
periodom od 200 ms: 100 ms ukljucena, 100 ms iskljucena.
Dioda je aktivna na visokom nivou (1 = svetli).

Pokretanje:
    python -m mpremote run zadatak_01_treperenje_LED.py
"""

from machine import Pin
import time

PIN_LED = "PA5"         # zelena LED (LD2) na Nucleo plocici
POLUPERIODA_MS = 100    # perioda 200 ms = 100 ms ukljuceno + 100 ms iskljuceno

led = Pin(PIN_LED, Pin.OUT, value=0)

while True:
    led.on()
    time.sleep_ms(POLUPERIODA_MS)
    led.off()
    time.sleep_ms(POLUPERIODA_MS)
