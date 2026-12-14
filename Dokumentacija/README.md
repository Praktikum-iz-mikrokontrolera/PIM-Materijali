# Dokumentacija

| Fajl | Opis |
|---|---|
| [`Uputstvo_setup_okruzenja_NUCLEO-L476RG.pdf`](Uputstvo_setup_okruzenja_NUCLEO-L476RG.pdf) | Korak po korak: Python, VS Code, upis MicroPython firmvera, prvi program, korisne komande i rešavanje problema |
| [`Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf`](Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf) | Električna šema razvojne ploče koja se koristi na vežbama |
| [`Sema_7seg_displej_PNP_tranzistori.png`](Sema_7seg_displej_PNP_tranzistori.png) | Isečak šeme displeja: zašto se cifra uključuje logičkom nulom (PNP tranzistori BC857) |

**Gde šta tražiti:**

- *Kako podesiti računar i pločicu* – **Uputstvo za setup okruženja**.
- *Na koji pin je vezana neka periferija* – **Šema razvojne ploče**. Isto ime linije na dva mesta (npr. `led1`, `sw1`, `mux1`) znači da su te tačke električno spojene.
- *Kako se upravlja displejom* – **Šema displeja** i biblioteka [`lib/sedmoseg.py`](../lib/sedmoseg.py).

Spoljna dokumentacija:

- [DS10198 – Datasheet STM32L476xx](https://www.st.com/resource/en/datasheet/stm32l476rg.pdf) – raspored pinova, alternativne funkcije, električne karakteristike
- [RM0351 – Reference manual STM32L4](https://www.st.com/resource/en/reference_manual/rm0351-stm32l47xxx-stm32l48xxx-stm32l49xxx-and-stm32l4axxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) – registri periferija (GPIO, tajmeri, UART, ADC…)
- [MicroPython – `machine.Pin`](https://docs.micropython.org/en/latest/library/machine.Pin.html) i [firmver za NUCLEO_L476RG](https://micropython.org/download/NUCLEO_L476RG/)
