import streamlit as st
from zahlen import*

class Script_Kgv:

    def script_kgv(self):

        # st.subheader("Kleinstes gemeinsames Vielfaches (kgV)")
        a_kgv = st.number_input("Zahl A", value = 12, step = 1, key = "input_a_kgv")
        b_kgv = st.number_input("Zahl B", value = 18, step = 1, key = "input_b_kgv")

        if st.button("Berechnen kgv", key = "btn_kgv"):

            a_int, b_int = int(a_kgv), int(b_kgv)
            ergebnis = kgv(a_int, b_int)
            g = ggt(a_int, b_int)
            st.success(f"Das kgV von {a_int} und {b_int} ist: {ergebnis}")

            with st.expander("Rechenweg anzeigen"):

                if a_int == 0 or b_int == 0:

                    st.write("Sobald eine Zahl 0 ist, ist das kgV gleich **0**.")

                else:

                    produkt = abs(a_int * b_int)
                    st.write(f"1. **ggT bestimmen:** ggT({a_int}, {b_int}) = **{g}**")
                    st.write(f"2. **Betrag des Produkts bilden:** |{a_int} · {b_int}| = **{produkt}**")
                    st.write(f"3. **Durch den ggT teilen:** {produkt} : {g} = **{ergebnis}**")