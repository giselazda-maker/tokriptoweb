import streamlit as st
from streamlit_option_menu import option_menu
import string

# ===============================
# DATA & FUNGSI ENKRIPSI
# ===============================
TABEL_JAWA = [
    "SJ26", "LR25", "TL24", "PP23", "LM22", "NM21",
    "PT20", "WL19", "SN18", "SP17", "SW16", "RL15",
    "TE14", "PB13", "LL12", "NB11", "PS10", "WS09",
    "SL08", "RP07", "SK06", "RK05", "TR04", "PR03",
    "SE02", "NK01"
]

ALFABET = {h: i+1 for i, h in enumerate(string.ascii_uppercase)}
ANGKA_KE_HURUF = {i+1: h for i, h in enumerate(string.ascii_uppercase)}

def enkrip(plaintext):
    plaintext = plaintext.upper()
    kata_kata = plaintext.split()
    hasil = []

    for kata in kata_kata:
        n = len(kata)
        for i, huruf in enumerate(kata):
            nilai = ALFABET[huruf]
            posisi = i + 1

            hitung = (nilai + posisi) * n
            mod = hitung % 26
            if mod == 0:
                mod = 26

            hasil.append(TABEL_JAWA[mod - 1])

    return "".join(hasil)

def dekrip(ciphertext, jumlah_huruf_per_kata):
    blok = [ciphertext[i:i+4] for i in range(0, len(ciphertext), 4)]
    hasil = []
    index = 0

    for n in jumlah_huruf_per_kata:
        for pos in range(1, n + 1):
            kode = blok[index]
            index += 1

            nilai = TABEL_JAWA.index(kode) + 1
            while nilai % n != 0:
                nilai += 26

            nilai = (nilai // n) - pos
            if nilai == 0:
                nilai = 26

            hasil.append(ANGKA_KE_HURUF[nilai])

        hasil.append(" ")

    return "".join(hasil).strip()

# ===============================
# SIDEBAR MENU
# ===============================
with st.sidebar:
    selected = option_menu(
        "Menu Enkripsi Jawa",
        ["Enkrip", "Dekrip"],
        default_index=0
    )

# ===============================
# HALAMAN ENKRIP
# ===============================
if selected == "Enkrip":
    st.title("Enkripsi Jawa")

    teks = st.text_input("Masukkan plaintext")
    if st.button("Enkrip"):
        if teks:
            hasil = enkrip(teks)
            st.success(f"Ciphertext: {hasil}")
        else:
            st.warning("Plaintext tidak boleh kosong")

# ===============================
# HALAMAN DEKRIP
# ===============================
elif selected == "Dekrip":
    st.title("Dekripsi Jawa")

    cipher = st.text_input("Masukkan ciphertext")
    jumlah = st.text_input("Jumlah huruf tiap kata (contoh: 6 4 3)")

    if st.button("Dekrip"):
        if cipher and jumlah:
            jumlah_list = list(map(int, jumlah.split()))
            hasil = dekrip(cipher, jumlah_list)
            st.success(f"Plaintext: {hasil}")
        else:
            st.warning("Semua input harus diisi")
