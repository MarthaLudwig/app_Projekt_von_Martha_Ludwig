import time

class Timer:

    def my_timer(self, f):

        # Misst die Ausführungszeit einer Funktion f.
        start_zeit = time.time()

        ergebnis = f() # Funktion wird komplett ohne Argumente aufgerufen

        end_zeit = time.time()
        laufzeit = end_zeit - start_zeit

        return ergebnis, laufzeit

    def m_t(self, zahl):

        sz = time.time()
        ez = time.time()
        lz = ez - sz

        return lz