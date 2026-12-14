#!/usr/bin/env python3
# W6D1 - Esercizio obbligatorio
# Calcola il perimetro della figura geometrica scelta dall'utente.

import math

print("Calcolo del perimetro")
print("1 - Quadrato")
print("2 - Cerchio")
print("3 - Rettangolo")

scelta = input("Scegli una figura (1-3): ")

if scelta == "1":
    lato = float(input("Inserisci il lato: "))
    perimetro = lato * 4
    print("Perimetro del quadrato:", perimetro)
elif scelta == "2":
    raggio = float(input("Inserisci il raggio: "))
    circonferenza = 2 * math.pi * raggio
    print("Circonferenza del cerchio:", round(circonferenza, 2))
elif scelta == "3":
    base = float(input("Inserisci la base: "))
    altezza = float(input("Inserisci l'altezza: "))
    perimetro = base * 2 + altezza * 2
    print("Perimetro del rettangolo:", perimetro)
else:
    print("Scelta non valida")
