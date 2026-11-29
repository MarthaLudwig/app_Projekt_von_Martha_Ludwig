# Imprtiere Funktionen aus den Untermoduln in den Paket-Nsamensraum
from .ausgabe import*
from .eingabe import*

# Instanzen direkt ins Paket erstellen
ausgabe = Ausgabe()
eingabe =  Eingabe()

ausgabe_eins = ausgabe.ausgabe_eins
ausgabe_zwei = ausgabe.ausgabe_zwei
ausgabe_drei = ausgabe.ausgabe_drei
ausgabe_vier = ausgabe.ausgabe_vier
ausgabe_fuenf = ausgabe.ausgabe_fuenf

eingabe_eins = eingabe.eingabe_eins
eingabe_zwei = eingabe.eingabe_zwei
eingabe_drei = eingabe.eingabe_drei
eingabe_vier = eingabe.eingabe_vier

__all__ausgabe_funktionen = ['ausgabe', 'ausgabe_eins', 'ausgabe_zwei', 'ausgabe_drei', 'ausgabe_vier', 'ausgabe_fuenf']

__all__eingabe_funktionen = ['eingabe', 'eingabe_eins', 'eingabe_zwei', 'eingabe_drei', 'eingabe_vier']

__all__funktionen = __all__ausgabe_funktionen + __all__eingabe_funktionen

__all__ = __all__funktionen