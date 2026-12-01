from scripte import*
import streamlit as st

st.set_page_config(page_title="Mathe-App von Martha Ludwig – ggT & kgV", page_icon="🧮", layout="centered",)

st.title("Mathe-App von Martha Ludwig")
st.caption("Kostenlose Rechner, Rechenwege und Übungsaufgaben zu ggT und kgV")

st.sidebar.title("Navigation")
bereich = st.sidebar.radio("Bereich wählen:", ["Start & Übungsheft", "ggT berechnen", "kgV berechnen", "Übungsmodus",],)

if bereich == "Start & Übungsheft":
    st.subheader("Willkommen!")
    st.write(
        "Hier kannst du den größten gemeinsamen Teiler (ggT) und das kleinste "
        "gemeinsame Vielfache (kgV) berechnen, Rechenwege nachvollziehen und "
        "direkt im Browser üben.")

    st.divider()
    st.subheader("Übungsheft als PDF (20 Aufgaben + Lösungen)")
    st.write(
        "Für noch mehr Training zum Ausdrucken oder Ausfüllen am Tablet: "
        "Merkblatt, Aufgabenblöcke und ausführliche Rechenwege."
    )
    st.link_button(
        "Übungsheft ggT & kgV kaufen für 6,00 Euro (PDF)",
        "https://payhip.com/MathemitMartha",
    )

elif bereich == "ggT berechnen":
    scriptggt()

elif bereich == "kgV berechnen":
    scriptkgv()

elif bereich == "Übungsmodus":
    scriptuebung()

st.divider()
with st.expander("Impressum"):
    st.write("**Angaben gemäß § 5 DDG (ehemals § 5 TMG)**")
    st.write("Martha Ludwig")
    st.write("Ehrensteig 49,99817 Eisenach.")
    st.write("**Kontakt:** Martha.Ludwig@gmail.com.")
    st.write("**Hinweis:** Privat- bzw. Lernprojekt; Inhalte und Aufgaben wurden sorgfältig erstellt.")