from ein_und_ausgabe import*

class Eingabe:

    def __init__(self):

        self._ausgabe = Ausgabe()

    def eingabe_eins(self):

        text = input("Bitte einen Text eingeben: ")

        return text

    def eingabe_zwei(self):

        while True:

            wert = input("Bitte eine ganze Zahl eingeben: ")
            try:

                return int(wert)

            except ValueError:

                self._ausgabe.ausgabe_fuenf(wert, "ist keine ganze Zahl, bitte erneut versuchen.")

    def eingabe_drei(self):

        while True:

            wert = input("Bitte eine reelle Zahl eingeben: ")
            try:

                return float(wert)

            except ValueError:

                self._ausgabe.ausgabe_fuenf(wert, "ist keine reelle Zahl, bitte erneut versuchen.")

    def eingabe_vier(self):

        while True:

            text = input("Bitte eine Operation eingeben: ")
            try:

                if text == "plus" or text == "minus" or text == "mult" or text == "pow":

                    return text

            except ValueError:

                self._ausgabe.ausgabe_eins(text, "ist keine zulässige Operation, bitte erneut versuchen")