# Vežbe 2 – Prekidi, sedmosegmentni displej i PWM

Prezentacija: [`prezentacija/PIM_Vezbe_02_Prekidi_displej_i_PWM.pdf`](prezentacija/PIM_Vezbe_02_Prekidi_displej_i_PWM.pdf)
Šema razvojne ploče: [`Dokumentacija/Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf`](../Dokumentacija/Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf)

## Teme

- Odskok kontakta: polling, odskok, debouncing
- Prekidi: pojam prekida, put od pina do rutine, ulazak u rutinu, dobra praksa (rutina registruje događaj, glavni program ga obrađuje)
- Električna šema razvojne ploče: diode i tasteri, displej, zujalica, konektori
- Sedmosegmentni displej: zajednička anoda, vremensko multipleksiranje
- PWM: perioda i faktor ispune

## Zadaci

| Zadatak | Opis | Rešenje |
|---|---|---|
| Zadatak 1 – Taster pali i gasi diodu | Svakim pritiskom plavog tastera SW1 menjati stanje zelene LED diode. Taster očitavati u glavnoj petlji (polling) i implementirati debouncing. | [`zadatak_01_taster_debouncing_polling.py`](resenja/zadatak_01_taster_debouncing_polling.py) |
| Zadatak 2 – Taster u prekidnoj rutini | Zelena LED dioda treperi u intervalima od 500 ms. Svakim pritiskom tastera SW1, preko prekidne rutine, menjati stanje plave LED diode na razvojnoj ploči. | [`zadatak_02_taster_u_prekidnoj_rutini.py`](resenja/zadatak_02_taster_u_prekidnoj_rutini.py) |
| Zadatak 3 – Jedna cifra na displeju | Na levoj poziciji displeja prikazati cifru 0–9. Svakim pritiskom tastera SW1 (prekid) uvećati cifru za jedan; posle 9 ide 0. | [`zadatak_03_jedna_cifra_na_displeju.py`](resenja/zadatak_03_jedna_cifra_na_displeju.py) |
| Zadatak 4 – Dvocifren broj na displeju | Na displeju prikazati broj 42 korišćenjem multipleksiranja; obe cifre naizmenično osvežavati u glavnoj petlji. | [`zadatak_04_dvocifren_broj_multipleksiranje.py`](resenja/zadatak_04_dvocifren_broj_multipleksiranje.py) |
| Zadatak 5 – Intenzitet LED diode pomoću PWM-a | PWM signalom upravljati sjajem zelene LED diode. Svakim pritiskom tastera povećati faktor ispune za 25 % (0 → 100 %), pa ponoviti ciklus. | [`zadatak_05_PWM_intenzitet_LED.py`](resenja/zadatak_05_PWM_intenzitet_LED.py) |

### Zadaci 3 i 4 – sa bibliotekom i bez nje

Glavna rešenja koriste biblioteku [`lib/sedmoseg.py`](../lib/sedmoseg.py), koja se pre pokretanja jednom prebaci na pločicu:

```
python -m mpremote mkdir :lib
python -m mpremote cp lib/sedmoseg.py :lib/sedmoseg.py
```

U folderu [`resenja/bez_biblioteke/`](resenja/bez_biblioteke) su ista rešenja bez biblioteke, korisna da se vidi šta se dešava „ispod haube“:

| Fajl | Pristup |
|---|---|
| [`zadatak_03_jedna_cifra_tabela.py`](resenja/bez_biblioteke/zadatak_03_jedna_cifra_tabela.py) | Segmenti iz tabele cifara `CIFRE` |
| [`zadatak_03_jedna_cifra_segment_po_segment.py`](resenja/bez_biblioteke/zadatak_03_jedna_cifra_segment_po_segment.py) | Svaki segment posebno, `if/elif` za svaku cifru |
| [`zadatak_04_multipleksiranje_tabela.py`](resenja/bez_biblioteke/zadatak_04_multipleksiranje_tabela.py) | Segmenti iz tabele cifara `CIFRE` |
| [`zadatak_04_multipleksiranje_segment_po_segment.py`](resenja/bez_biblioteke/zadatak_04_multipleksiranje_segment_po_segment.py) | Svaki segment posebno, `if/elif` za svaku cifru |

Zašto se cifra uključuje logičkom nulom: [`Dokumentacija/Sema_7seg_displej_PNP_tranzistori.png`](../Dokumentacija/Sema_7seg_displej_PNP_tranzistori.png).

## Pokretanje

```
python -m mpremote run Vezbe_02_Prekidi_displej_i_PWM/resenja/zadatak_02_taster_u_prekidnoj_rutini.py
```
