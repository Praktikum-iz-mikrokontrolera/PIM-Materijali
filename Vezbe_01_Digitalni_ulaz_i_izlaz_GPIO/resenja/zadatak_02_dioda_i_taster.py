"""
Vezbe 1, Zadatak 2 - dioda i taster

LED dioda svetli dok je plavi taster pritisnut, a gasi se kada se pusti.

Taster je vezan izmedju pina i mase i koristi pull-up otpornik,
pa je aktivan na NISKOM nivou: pritisnut = 0, pusten = 1.

Pokretanje:
    python -m mpremote run zadatak_02_dioda_i_taster.py
"""

from machine import Pin
import time

PIN_LED = "PA5"         # zelena LED (LD2) na Nucleo plocici
PIN_TASTER = "PC13"     # plavi taster (B1) na Nucleo plocici, pritisnut = 0

led = Pin(PIN_LED, Pin.OUT, value=0)
taster = Pin(PIN_TASTER, Pin.IN)

while True:
    if taster.value() == 0:     # taster pritisnut
        led.on()
    else:                       # taster pusten
        led.off()
    time.sleep_ms(10)
