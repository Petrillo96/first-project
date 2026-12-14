#!/usr/bin/env python3
# W6D1 - Esercizio facoltativo
# L'utente inserisce un solo valore all'inizio. Per ogni figura scelta il
# programma calcola perimetro e area, e l'area diventa il valore di partenza
# della figura successiva. Ogni figura usata viene tolta dalle opzioni.

import math

figure = ["Quadrato", "Rettangolo", "Cerchio"]

valore = float(input("Inserisci il valore iniziale: "))

while figure:
    print()
    print("Figure disponibili:")
    for numero, nome in enumerate(figure, start=1):
        print(numero, "-", nome)

    scelta = input("Scegli una figura: ")
    if not scelta.isdigit() or not 1 <= int(scelta) <= len(figure):
        print("Scelta non valida, riprova.")
        continue

    figura = figure.pop(int(scelta) - 1)

    if figura == "Quadrato":
        lato = valore
        perimetro = lato * 4
        area = lato * lato
        print(f"Quadrato -> lato = {lato:g}; perimetro = {perimetro:g}; area = {area:g}")
    elif figura == "Rettangolo":
        # come nell'esempio della traccia: base = valore, altezza = meta' del valore
        base = valore
        altezza = valore / 2
        perimetro = base * 2 + altezza * 2
        area = base * altezza
        print(f"Rettangolo -> base = {base:g}, altezza = {altezza:g}; "
              f"perimetro = {perimetro:g}; area = {area:g}")
    else:
        raggio = valore
        perimetro = 2 * math.pi * raggio
        area = math.pi * raggio ** 2
        print(f"Cerchio -> raggio = {raggio:g}; circonferenza = {perimetro:.2f}; "
              f"area = {area:.2f}")

    valore = area

print()
print("Tutte le figure sono state calcolate.")
