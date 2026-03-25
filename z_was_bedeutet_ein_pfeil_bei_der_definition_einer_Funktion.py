"""
In Python ist der Pfeil -> Teil der sogenannten Type Hints (Typ-Hinweise). 
Er wird in der Funktionsdefinition verwendet, um anzugeben, 
welchen Datentyp die Funktion als Ergebnis zurückgibt.

Keine Auswirkung auf die Logik: Wichtig ist zu wissen, dass Python diesen Pfeil 
beim Ausführen des Codes ignoriert. Wenn du -> int schreibst, aber versehentlich 
einen Text zurückgibst, wird Python das Programm trotzdem ohne Fehlermeldung starten.
"""

# Hier ist ein einfaches Beispiel:
def addiere(a: int, b: int) -> int:
    return a + b