# Praktikum iz mikrokontrolera – vežbe (MicroPython)

Materijali sa vežbi iz predmeta **Praktikum iz mikrokontrolera** (Odsek za elektroniku, ETF Beograd): prezentacije, zadaci, rešenja i biblioteke za pločicu **NUCLEO STM32L476RG** sa razvojnom pločom, u jeziku **MicroPython**.

## Sadržaj

| Vežbe | Tema |
|---|---|
| [Vežbe 1 – Digitalni ulaz i izlaz (GPIO)](Vezbe_01_Digitalni_ulaz_i_izlaz_GPIO) | Razvojno okruženje, MicroPython, organizacija memorije, GPIO, push-pull i open drain, LED, taster, pull-up, detekcija ivice |
| [Vežbe 2 – Prekidi, sedmosegmentni displej i PWM](Vezbe_02_Prekidi_displej_i_PWM) | Odskok kontakta i debouncing, prekidi, šema razvojne ploče, sedmosegmentni displej, multipleksiranje, softverski PWM |
| [Biblioteke (`lib/`)](lib) | `sedmoseg.py` – drajver za dvocifreni sedmosegmentni displej |
| [Dokumentacija](Dokumentacija) | Uputstvo za podešavanje okruženja, šema razvojne ploče, šema displeja |

Svaki folder sa vežbama ima:

- `README.md` – teme i tekstovi zadataka,
- `prezentacija/` – slajdovi sa vežbi (PDF),
- `resenja/` – rešenja zadataka (`.py` fajlovi koji se pokreću na pločici).

## Struktura repozitorijuma

```
PIM-MicroPython/
├── Dokumentacija/
│   ├── Uputstvo_setup_okruzenja_NUCLEO-L476RG.pdf
│   ├── Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf
│   └── Sema_7seg_displej_PNP_tranzistori.png
├── lib/
│   └── sedmoseg.py
├── Vezbe_01_Digitalni_ulaz_i_izlaz_GPIO/
│   ├── prezentacija/
│   └── resenja/
│       ├── zadatak_01_treperenje_LED.py
│       ├── zadatak_02_dioda_i_taster.py
│       └── zadatak_03_promena_stanja_diode_polling.py
└── Vezbe_02_Prekidi_displej_i_PWM/
    ├── prezentacija/
    └── resenja/
        ├── zadatak_01_taster_debouncing_polling.py
        ├── ...
        ├── zadatak_05_PWM_intenzitet_LED.py
        └── bez_biblioteke/
```

## Brzi start

Detaljno uputstvo (Python, VS Code, upis firmvera, prvi program) je u [`Dokumentacija/Uputstvo_setup_okruzenja_NUCLEO-L476RG.pdf`](Dokumentacija/Uputstvo_setup_okruzenja_NUCLEO-L476RG.pdf). Ukratko:

1. Instalirati **Python 3** i **Visual Studio Code** (sa ekstenzijom *Python*).
2. Sa [micropython.org/download/NUCLEO_L476RG](https://micropython.org/download/NUCLEO_L476RG/) preuzeti `.hex` firmver i prevući ga na disk `NODE_L476RG`.
3. Instalirati alat za rad sa pločicom: `pip install mpremote`
4. Klonirati repozitorijum (ili preuzeti ZIP) u folder **bez razmaka i slova č, ć, š, ž, đ** u putanji, npr. `C:\pim\`, i otvoriti ga u VS Code-u (*File → Open Folder*).
5. Pokrenuti rešenje, npr.:

   ```
   python -m mpremote run Vezbe_01_Digitalni_ulaz_i_izlaz_GPIO/resenja/zadatak_01_treperenje_LED.py
   ```

### Korisne komande

| Komanda | Šta radi |
|---|---|
| `python -m mpremote run fajl.py` | Pokreće program iz RAM-a; staje na `Ctrl+C`, nestaje posle RESET-a |
| `python -m mpremote cp fajl.py :main.py` | Upisuje program trajno – pokreće se pri svakom uključenju |
| `python -m mpremote rm :main.py` | Briše trajno upisani program |
| `python -m mpremote repl` | REPL (`>>>`) na pločici; izlaz `Ctrl+]` |
| `python -m mpremote devs` | Prikazuje na kom je portu pločica |

Uvek `python -m mpremote …`, a ne samo `mpremote` – tako radi bez podešavanja `PATH`-a.

### Biblioteke

Zadaci koji koriste biblioteku (npr. `import sedmoseg`) zahtevaju da se ona jednom prebaci u folder `lib/` na pločici:

```
python -m mpremote mkdir :lib
python -m mpremote cp lib/sedmoseg.py :lib/sedmoseg.py
```

Biblioteka ostaje u FLASH memoriji i posle isključenja. Detalji su u [`lib/README.md`](lib/README.md).

## Hardver

- **NUCLEO-L476RG** – mikrokontroler STM32L476RG (Arm Cortex-M4, 80 MHz, 1 MB Flash, 128 KB SRAM) i ST-Link programator.
- **Razvojna ploča (STM MotherBoard v1.1)** – LED diode, tasteri, dvocifreni sedmosegmentni displej, potenciometri, OLED, zujalica, mikroBUS i spoljni konektori. Šema je u [`Dokumentacija/Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf`](Dokumentacija/Sema_razvojne_ploce_STM_MotherBoard_v1.1.pdf).

| Periferija | Pin |
|---|---|
| Zelena LED (LD2, Nucleo) | `PA5` |
| Plavi taster (B1 / SW1, Nucleo), pritisnut = 0 | `PC13` |
| Plava LED (razvojna ploča) | `PB15` |
| Displej – segmenti a, b, c, d, e, f, g | `PA10`, `PA9`, `PA8`, `PB10`, `PB5`, `PB4`, `PB3` |
| Displej – izbor leve / desne cifre | `PB6` / `PC7` |

## Greške i predlozi

Greške i predloge: otvorite [Issue](../../issues).
