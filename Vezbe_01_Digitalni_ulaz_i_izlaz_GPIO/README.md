# Vežbe 1 – Digitalni ulaz i izlaz (GPIO)

Prezentacija: [`prezentacija/PIM_Vezbe_01_GPIO.pdf`](prezentacija/PIM_Vezbe_01_GPIO.pdf)

## Teme

- Razvojno okruženje i platforma: Visual Studio Code, NUCLEO STM32L476RG, MicroPython, dokumentacija
- Organizacija memorije i izvršavanje programa: firmver i korisnički kod, `mpremote run` i `mpremote cp`
- Digitalni pin: pojam GPIO, trostatički bafer, registri porta (`MODER`, `ODR`, `IDR`…)
- Pin kao izlaz: push-pull i open drain, smer struje, vezivanje LED diode
- Pin kao ulaz: pull-up i pull-down otpornici, taster
- Detekcija ivice programskim očitavanjem (polling)

## Zadaci

| Zadatak | Opis | Rešenje |
|---|---|---|
| Zadatak 1 – Treperenje LED diode | Uključivati i isključivati LED diodu sa periodom od 200 ms (100 ms uključeno, 100 ms isključeno). Dioda je aktivna na visokom nivou. | [`zadatak_01_treperenje_LED.py`](resenja/zadatak_01_treperenje_LED.py) |
| Zadatak 2 – Dioda i taster | LED dioda svetli dok je taster pritisnut, a gasi se kada se taster pusti. Taster je vezan na masu i koristi pull-up, pa je aktivan na niskom nivou. | [`zadatak_02_dioda_i_taster.py`](resenja/zadatak_02_dioda_i_taster.py) |
| Zadatak 3 – Promena stanja diode (polling) | Svaki pritisak tastera menja stanje LED diode. Pin očitavati u glavnoj petlji i reagovati samo na prelaz sa 1 na 0. | [`zadatak_03_promena_stanja_diode_polling.py`](resenja/zadatak_03_promena_stanja_diode_polling.py) |

U Zadatku 3 jedan pritisak ponekad promeni diodu više puta – to je posledica odskoka kontakta, koji se rešava na [Vežbama 2](../Vezbe_02_Prekidi_displej_i_PWM).

## Pokretanje

```
python -m mpremote run Vezbe_01_Digitalni_ulaz_i_izlaz_GPIO/resenja/zadatak_01_treperenje_LED.py
```
