import random
import streamlit as st
from zahlen import *


class Script_Uebung:

    def _neueaufgabe(self, modus):
        a = random.randint(4, 36)
        b = random.randint(4, 36)
        st.session_state["ueb_a"] = a
        st.session_state["ueb_b"] = b
        st.session_state["ueb_modus"] = modus
        st.session_state["ueb_status"] = ""
        st.session_state["ueb_feedback"] = ""

    def scriptuebung(self):
        st.subheader("Übungsmodus für ggT und kgV")
        aufgabentyp = st.radio(
            "Was möchtest du üben?",
            ["ggT", "kgV"],
            horizontal=True,
            key="ueb_typ_radio",
        )

        if (
            "ueb_a" not in st.session_state
            or st.session_state.get("ueb_modus") != aufgabentyp
        ):
            self._neueaufgabe(aufgabentyp)

        a = st.session_state["ueb_a"]
        b = st.session_state["ueb_b"]
        loesung = ggt(a, b) if aufgabentyp == "ggT" else kgv(a, b)

        st.markdown(f"### Aufgabe: Bestimme das **{aufgabentyp}** von **{a}** und **{b}**.")

        antwort = st.number_input(
            "Deine Lösung",
            value=1,
            step=1,
            key="ueb_antwort_input",
        )

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Lösung prüfen", key="btn_ueb_pruefen"):
                if int(antwort) == int(loesung):
                    st.session_state["ueb_status"] = "success"
                    st.session_state["ueb_feedback"] = (
                        f"Richtig! Das {aufgabentyp} von {a} und {b} ist **{loesung}**."
                    )
                else:
                    st.session_state["ueb_status"] = "error"
                    st.session_state["ueb_feedback"] = (
                        f"Noch nicht ganz. Deine Eingabe war {int(antwort)}. Versuche es noch einmal oder nutze den Tipp."
                    )
        with col2:
            if st.button("Neue Aufgabe", key="btn_ueb_neu"):
                self._neueaufgabe(aufgabentyp)
                st.rerun()

        feedback = st.session_state.get("ueb_feedback", "")
        status = st.session_state.get("ueb_status", "")
        if feedback:
            if status == "success":
                st.success(feedback)
            elif status == "error":
                st.error(feedback)

        with st.expander("Tipp anzeigen"):
            if aufgabentyp == "ggT":
                st.write(f"Suche die größte Zahl, durch die sowohl **{a}** als auch **{b}** ohne Rest teilbar sind.")
            else:
                st.write(f"Schreibe Vielfache von **{a}** und **{b}** auf, bis du die erste gemeinsame Zahl findest.")

        with st.expander("Lösung und Rechenweg anzeigen"):
            st.write(f"**Richtige Lösung:** {loesung}")
            if aufgabentyp == "ggT":
                x, y = a, b
                while y != 0:
                    st.write(f"• {x} = {x // y} · {y} + {x % y}")
                    x, y = y, x % y
            else:
                g = ggt(a, b)
                st.write(f"• ggT({a}, {b}) = {g}")
                st.write(f"• kgV = ({a} · {b}) : {g} = {(a * b) // g}")