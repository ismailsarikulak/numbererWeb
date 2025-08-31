import random 
import streamlit as st
from modules import degerlendir

st.title("Sayı Tahmin Oyunu")
st.write("3 basamaklı bir sayı tahmin edin. Her tahminden sonra, '+' doğru basamak ve '-' yanlış pozisyondaki doğru basamakları gösterir.")

if st.button("Yeni Oyun", ):
    st.session_state.gizli_sayi = str(random.randint(1000, 9999))
    st.session_state.tahmin = 1000
    st.session_state.sonuc = []
    st.success("Yeni oyun başladı!")


#______ SIDEBAR _____
st.sidebar.header("Ayarlar")
st.sidebar.write("Oyunu sıfırlamak için aşağıdaki butona basın.")

if st.sidebar.button("Oyunu Sıfırla"):
    st.session_state.gizli_sayi = str(random.randint(1000, 9999))
    st.session_state.tahmin = 1000
    st.success("Oyun sıfırlandı!")
# ______ END SIDEBAR _____


st.session_state.setdefault("gizli_sayi", str(random.randint(1000, 9999)))
st.session_state.setdefault("sonuc", [])
st.session_state.setdefault("tahmin", 1000)
st.session_state.setdefault("numpad_input", "")
st.write("Gizli Sayı:", st.session_state.gizli_sayi)  # Test amaçlı, gerçek oyunda gizli kalmalı


cols = st.columns(4)
for i in range(4):
    value = st.session_state.numpad_input[i] if i < len(st.session_state.numpad_input) else ""
    cols[i].text_area(label="", value=value, key=f"digit_{i}", max_chars=1, height=80)


# Numpad grid for input
st.write("Numpad ile tahmin girin:")

numpad_cols = st.columns(3)
numpad_numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [0]
]

if "numpad_input" not in st.session_state:
    st.session_state.numpad_input = ""
    
def append_digit(digit):
    if len(st.session_state.numpad_input) < 3:
        st.session_state.numpad_input += str(digit)

    elif len(st.session_state.numpad_input) == 3 :
        st.session_state.numpad_input += str(digit)

        st.session_state.tahmin = int(st.session_state.numpad_input)

def clear_input():
    st.session_state.numpad_input = ""

for row in numpad_numbers[:-1]:
    cols = st.columns(3)
    for idx, num in enumerate(row):
        if cols[idx].button(str(num), key=f"numpad_{num}"):
            append_digit(num)

# Last row for 0 and clear
cols = st.columns(3)
if cols[1].button("0", key="numpad_0"):
    append_digit(0)
if cols[2].button("Sil", key="numpad_clear"):
    clear_input()

st.write(f"Numpad Girişi: {st.session_state.numpad_input}")

if st.button("Tahmin Et"):
    st.write(str(st.session_state.tahmin))
    tahmin_str = str(st.session_state.tahmin)
    st.write( str(st.session_state.tahmin) ) 
    gizli_sayi = st.session_state.gizli_sayi
    sonuc = degerlendir(tahmin_str, gizli_sayi)
    st.session_state.sonuc.append(sonuc)
    st.write(f"Tahmin Sonucu: {sonuc}")
    clear_input()

    if sonuc == "+++":  # Tüm basamaklar doğruysa
        st.success(f"Tebrikler! Doğru sayıyı buldunuz: {gizli_sayi}")
        st.session_state.gizli_sayi = str(random.randint(1000, 9999))  # Yeni bir sayı oluştur
        st.session_state.tahmin = 1000  # Tahmini sıfırla

        st.balloons()
st.table(st.session_state.sonuc)
    

