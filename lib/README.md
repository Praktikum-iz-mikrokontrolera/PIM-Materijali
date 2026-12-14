# Biblioteke

Moduli koji se koriste u više zadataka. Prebacuju se jednom u folder `lib/` na pločici, odakle ih `import` pronalazi.

```
python -m mpremote mkdir :lib
python -m mpremote cp lib/sedmoseg.py :lib/sedmoseg.py
```

Provera: `python -m mpremote ls :lib`

## `sedmoseg.py` – dvocifreni sedmosegmentni displej

Displej na razvojnoj ploči je sa **zajedničkom anodom**: segment svetli kada je na pinu `0`, a cifra se uključuje sa `0` preko PNP tranzistora (vidi [šemu](../Dokumentacija/Sema_7seg_displej_PNP_tranzistori.png)). Biblioteka sakriva obe inverzije, pa se radi sa „normalnom“ logikom.

| Funkcija | Šta radi |
|---|---|
| `Displej()` | Podešava pinove; na početku je sve ugašeno |
| `prikazi(pozicija, cifra)` | Prikazuje cifru 0–9 na poziciji `LEVA` ili `DESNA` (druga se gasi) |
| `prikazi_broj(broj, vreme_cifre_ms=5)` | Jedan krug multipleksiranja za broj 0–99; poziva se u glavnoj petlji |
| `ugasi()` | Isključuje obe cifre |
| `postavi_segmente(cifra)` | Postavlja segmente za cifru, bez uključivanja pozicije |
| `ukljuci(pozicija)` | Uključuje cifru na poziciji `LEVA` ili `DESNA` |

```python
import sedmoseg

displej = sedmoseg.Displej()

# jedna cifra
displej.prikazi(sedmoseg.LEVA, 7)

# dve cifre (multipleksiranje)
while True:
    displej.prikazi_broj(42)
```

Podrazumevani pinovi su za razvojnu ploču STM MotherBoard v1.1 (segmenti `PA10, PA9, PA8, PB10, PB5, PB4, PB3`, cifre `PB6, PC7`). Za drugačije povezivanje pinovi se prosleđuju konstruktoru:

```python
displej = sedmoseg.Displej(pinovi_segmenata=("PA0", ...), pinovi_cifara=("PB0", "PB1"))
```
