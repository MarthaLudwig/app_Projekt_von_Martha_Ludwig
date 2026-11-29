from ausnahmen import*

class Basis:

    def __init__(self, text):

        self.aus = text
        self.wert = ""

    # Getter für die Zahl
    def get_wert(self):

        if self.aus != 0:

            return self.aus

        return self.wert

    # Setter für die Zahl
    def set_wert(self, wert, text):

        self.aus = ausnahme_fuenf(wert, text)
        if self.aus == 0:

            self.wert = wert