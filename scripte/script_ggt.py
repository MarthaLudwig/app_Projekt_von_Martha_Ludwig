import streamlit as st
from zahlen import*

class Script_Ggt:

    def ggt_rechenweg(self, a, b):
        x, y = abs(int(a)), abs(int(b))
        schritte = []
        while y != 0:
            q = x // y
            r = x % y
            schritte.append(f"{x} = {q} · {y} + {r}")
            x, y = y, r
        return x, schritte

    def script_ggt(self):

        # st.subheader("Größter gemeinsamer Teiler (ggT)")
        a_ggt = st.number_input("Zahl A", value = 12, step = 1, key = "input_a_ggt")
        b_ggt = st.number_input("Zahl B", value = 18, step = 1, key = "input_b_ggt")

        if st.button("Berechnen ggt", key = "btn_ggt"):

            ergebnis = ggt(int(a_ggt), int(b_ggt))
            _, schritte = self.ggt_rechenweg(a_ggt, b_ggt)
            st.success(f"Der ggT von {int(a_ggt)} und {int(b_ggt)} ist: {ergebnis}")

            with st.expander("Rechenweg anzeigen (Euklidischer Algorithmus)"):

                if schritte:

                    for schritt in schritte:

                        st.write(f"• {schritt}")

                else:

                    st.write("Keine Division nötig, da eine Zahl 0 ist.")

                st.write(f"**Ergebnis:** Der letzte von 0 verschiedene Rest bzw. Wert ist **{ergebnis}**.")