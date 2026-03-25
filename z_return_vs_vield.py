"""
Der Hauptunterschied zwischen return und yield liegt darin, wie die Funktion den Status 
und den Kontrollfluss verwaltet. Während return eine Funktion beendet, pausiert yield 
sie lediglich.

Hier ist der direkte Vergleich:

1. return: Das endgültige Ende
Wenn eine Funktion ein return erreicht, gibt sie einen Wert an den Aufrufer zurück und 
wird sofort beendet. Alle lokalen Variablen innerhalb der Funktion werden gelöscht. Wenn 
du die Funktion erneut aufrufst, beginnt sie wieder ganz von vorne.

2. yield: Der "Pausenknopf" (Generatoren)
Eine Funktion, die yield verwendet, wird zu einem Generator. Wenn yield aufgerufen wird, 
gibt die Funktion ebenfalls einen Wert zurück, aber sie wird an genau dieser Stelle 
pausiert. Der aktuelle Zustand (alle Variablen und der Zeiger in der Logik) wird 
gespeichert. Beim nächsten Aufruf macht die Funktion genau dort weiter, 
wo sie aufgehört hat.

Wann benutzt man was?

Benutze return, wenn du ein fertiges Ergebnis brauchst und die Datenmenge klein genug 
für den Arbeitsspeicher ist.

Benutze yield, wenn du über riesige Datenmengen iterieren möchtest 
(z. B. Zeilen einer 10GB Textdatei lesen), ohne den gesamten Speicher zu sprengen,
oder wenn du einen unendlichen Datenstrom erzeugst.
"""

# Mit return: Die Funktion muss erst die komplette Liste erstellen
def return_zahlen(n):
    ergebnis = []
    for i in range(n):
        ergebnis.append(i)
    return ergebnis

# Mit yield: Die Funktion gibt Zahlen nacheinander "auf Bestellung" heraus
def yield_zahlen(n):
    for i in range(n):
        yield i

# Anwendung
print(return_zahlen(3))  # Ausgabe: [0, 1, 2]

gen = yield_zahlen(3)
print(next(gen))  # Ausgabe: 0
print(next(gen))  # Ausgabe: 1 (macht da weiter, wo es bei 0 aufgehört hat)
print(gen)        # Ausgabe: <generator object yield_zahlen at ...>