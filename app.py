
import streamlit as st
from datetime import datetime, time


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Haid Tracker",
    page_icon="🩸",
    layout="wide"
)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    font-family: 'Poppins', sans-serif;
}

h1, h2, h3, h4, p, label, button {
    font-family: 'Poppins', sans-serif !important;
}

[data-testid="stMetricValue"] {
    font-family: 'Poppins', sans-serif !important;
}
</style>
""", unsafe_allow_html=True)


st.title("🩸 Haid Tracker")
st.caption("Catatan dan perhitungan masa haid")


# ==========================================
# 2. FUNGSI BANTU
# ==========================================

def format_durasi(detik):
    detik = int(round(detik))

    hari = detik // 86400
    detik %= 86400

    jam = detik // 3600
    detik %= 3600

    menit = detik // 60

    hasil = []

    if hari:
        hasil.append(f"{hari} hari")
    if jam:
        hasil.append(f"{jam} jam")
    if menit:
        hasil.append(f"{menit} menit")

    return " ".join(hasil) if hasil else "0 menit"


def gabungkan_waktu(tanggal, jam):
    return datetime.combine(tanggal, jam)


# ==========================================
# 3. INPUT DATA
# ==========================================

kolom_kd1, kolom_kd2 = st.columns(2)

with kolom_kd1:
    st.subheader("🩸 Darah Pertama (KD1)")

    st.markdown("**Mulai KD1**")
    tanggal_mulai_1 = st.date_input(
        "Tanggal mulai",
        value=None,
        key="tanggal_mulai_1"
    )

    jam_mulai_1 = st.time_input(
        "Jam mulai",
        value=time(0, 0),
        key="jam_mulai_1",
        step=60
    )

    st.markdown("**Akhir KD1**")
    tanggal_akhir_1 = st.date_input(
        "Tanggal akhir",
        value=None,
        key="tanggal_akhir_1"
    )

    jam_akhir_1 = st.time_input(
        "Jam akhir",
        value=time(0, 0),
        key="jam_akhir_1",
        step=60
    )


with kolom_kd2:
    st.subheader("🩸 Darah Kedua (KD2)")

    st.markdown("**Mulai KD2**")
    tanggal_mulai_2 = st.date_input(
        "Tanggal mulai",
        value=None,
        key="tanggal_mulai_2"
    )

    jam_mulai_2 = st.time_input(
        "Jam mulai",
        value=time(0, 0),
        key="jam_mulai_2",
        step=60
    )

    st.markdown("**Akhir KD2**")
    tanggal_akhir_2 = st.date_input(
        "Tanggal akhir",
        value=None,
        key="tanggal_akhir_2"
    )

    jam_akhir_2 = st.time_input(
        "Jam akhir",
        value=time(0, 0),
        key="jam_akhir_2",
        step=60
    )


# ==========================================
# 4. PROSES PERHITUNGAN
# ==========================================

st.divider()

if st.button("Hitung", type="primary", use_container_width=True):

    # Validasi tanggal
    if any(x is None for x in [
        tanggal_mulai_1,
        tanggal_akhir_1,
        tanggal_mulai_2,
        tanggal_akhir_2
    ]):
        st.warning("Lengkapi semua tanggal terlebih dahulu.")

    else:
        # Menggabungkan tanggal dan jam
        k1_mulai = gabungkan_waktu(
            tanggal_mulai_1, jam_mulai_1
        )

        k1_akhir = gabungkan_waktu(
            tanggal_akhir_1, jam_akhir_1
        )

        k2_mulai = gabungkan_waktu(
            tanggal_mulai_2, jam_mulai_2
        )

        k2_akhir = gabungkan_waktu(
            tanggal_akhir_2, jam_akhir_2
        )

        # Validasi urutan waktu
        if k1_akhir <= k1_mulai:
            st.error("Waktu akhir KD1 tidak valid.")

        elif k2_mulai <= k1_akhir:
            st.error("Waktu mulai KD2 harus setelah KD1 berakhir.")

        elif k2_akhir <= k2_mulai:
            st.error("Waktu akhir KD2 tidak valid.")

        else:
            # Menghitung durasi
            kd1 = (k1_akhir - k1_mulai).total_seconds()
            B = (k2_mulai - k1_akhir).total_seconds()
            kd2 = (k2_akhir - k2_mulai).total_seconds()

            total = kd1 + B + kd2
            batas = 15 * 24 * 60 * 60

            # Menghitung penyempurna masa suci
            kekurangan = max(0, batas - B)
            istihadhah = min(kd2, kekurangan)
            sisa = kd2 - istihadhah

            # ==================================
            # 5. HASIL KLASIFIKASI
            # ==================================

            st.subheader("Hasil Klasifikasi")

            if total <= batas:
                st.success("Klasifikasi: HAID")

                st.write(
                    "KD1 + B + KD2 ≤ 15 hari"
                )

            else:
                st.markdown(
                    f"### Istihadhah penyempurna suci"
                )
            
                st.subheader(format_durasi(istihadhah))

                if sisa > 0:
                    st.markdown(
                        "**Sisa KD2:** "
                        + format_durasi(sisa)
                    )

                    st.caption(
                        "Sisa KD2 berpotensi menjadi haid kedua "
                        "jika memenuhi syarat."
                    )

                else:
                    st.markdown(
                        "Seluruh KD2 merupakan istihadhah "
                        "penyempurna suci."
                    )

            # ==================================
            # 6. RINCIAN PERHITUNGAN
            # ==================================

            with st.expander("▼ Lihat rincian perhitungan"):

                st.markdown("**Data waktu**")

                st.write("Mulai KD1:", k1_mulai)
                st.write("Akhir KD1:", k1_akhir)
                st.write("Mulai KD2:", k2_mulai)
                st.write("Akhir KD2:", k2_akhir)

                st.divider()

                st.markdown("**Durasi**")

                st.write("KD1:", format_durasi(kd1))
                st.write("B:", format_durasi(B))
                st.write("KD2:", format_durasi(kd2))

                st.divider()

                st.write(
                    "Total KD1 + B + KD2:",
                    format_durasi(total)
                )

                st.write(
                    "Batas maksimal:",
                    format_durasi(batas)
                )

                st.divider()

                st.write(
                    "Kekurangan masa suci (15 hari - B):",
                    format_durasi(kekurangan)
                )

                st.write(
                    "Istihadhah penyempurna suci:",
                    format_durasi(istihadhah)
                )

                st.write(
                    "Sisa KD2:",
                    format_durasi(sisa)
                )
                st.write(
                    "Perbandingan KD1 + B + KD2:",
                    format_durasi(total)
                )
                
                st.write(
                    "Apakah melebihi 15 hari?:",
                    "Ya" if total > batas else "Tidak"
                )
