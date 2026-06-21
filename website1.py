import streamlit as st

# 1. KONFIGURASI HALAMAN (Biar tab browser-mu ada ikon dan judul keren)
st.set_page_config(
    page_title="Fear4Sin. | Indie Game Dev Hub",
    page_icon="🎮",
    layout="centered"
)

# 2. TRIK MOTIF & DESIGN (Memasukkan CSS kustom untuk latar belakang dan font)
st.markdown("""
    <style>
    /* Mengubah warna latar belakang utama dan teks */
    .stApp {
        background: linear-gradient(135deg, #1e1e2f 0%, #111119 100%);
        color: #f0f0f5;
    }
    /* Membuat kotak (card) mengkilap untuk info game */
    .game-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    .game-title {
        color: #ff4b4b;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# 3. HEADER UTAMA (Pake emoji dan style teks)
st.markdown("<h1 style='text-align: center; color: #00ffcc;'>🎮 FEAR4SIN. GAME STUDIO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-style: italic; color: #888;'>\"Building the next big indie game, one error at a time.\"</p>", unsafe_allow_html=True)
st.write("---")

# 4. KONTEN UTAMA - PROFILE & PROGRESS
col1, col2 = st.columns([1, 2])

with col1:
    # Tempat naruh status dev
    st.markdown("### 🛠️ Current Status")
    st.success("🟢 Learning Unity")
    st.info("🔵 Web: Python")
    st.warning("🟡 Project: Secret 2D Game")

with col2:
    st.markdown("### 🚀 About Me")
    st.write("Yo! Gw adalah indie developer yang lagi berjuang ngebuat game impian pake **Unity Engine**. Website ini bakal jadi saksi bisu perjalanan gw dari nol sampai game gw rilis di Steam!")

st.write("---")

# 5. KOTAK INFO GAME (Pake Motif Card Glassmorphism dari CSS tadi)
st.markdown("### 🕹️ My Projects")

st.markdown("""
    <div class='game-card'>
        <h3 class='game-title'>🔥 Project: Codename 'Dino-Evolved'</h3>
        <p><b>Engine:</b> Unity (C#)</p>
        <p><b>Genre:</b> Action Platformer 2D</p>
        <p><b>Status:</b> Prototipe pergerakan karakter dan sistem lompat mekanik.</p>
        <div style='background-color: #222; border-radius: 10px; padding: 5px;'>
            <p style='color: #00ffcc; margin: 5px;'>⏳ Development Progress: <b>15%</b></p>
        </div>
    </div>
""", unsafe_allow_html=True)

# 6. TOMBOL INTERAKTIF DENGAN EFEK REWARD
st.write("---")
st.markdown("<p style='text-align: center;'>Suka dengan kegigihan gw? Tekan tombol di bawah buat semangatin!</p>", unsafe_allow_html=True)

# Membikin tombol center secara trik Streamlit
_, col_tombol, _ = st.columns([1,1,1])
with col_tombol:
    if st.button("🚀 KASIH SEMANGAT!", use_container_width=True):
        st.balloons() # Efek Balon Terbang
        st.snow()     # Efek Salju Turun barengan biar rame!
        st.toast("Terima kasih dukungannya, Bro! Auto semangat ngoding Unity!", icon="🔥")
# 6. TOMBOL INTERAKTIF UNTUK DONASI / DUKUNGAN

st.write("---")

st.markdown("<p style='text-align: center;'>Suka dengan kegigihan gw? Tekan tombol di bawah buat semangatin via SociaBuzz!</p>", unsafe_allow_html=True)



# Membuat tombol di posisi tengah (center)

_, col_tombol, _ = st.columns([1,1,1])

with col_tombol:

    # GANTI link di bawah ini dengan URL akun SociaBuzz kamu sendiri ya!

    st.link_button(

        "☕ Dukung via SociaBuzz", 

        "https://sociabuzz.com/fear4sin_/tribe",  # <-- Ganti ini dengan link SociaBuzz-mu

        use_container_width=True

    )