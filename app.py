import streamlit as st
import os

# Sahifa dizayni va sarlavhasi
st.set_page_config(page_title="Fizika fanidan testlar to'plami", page_icon="⚛️")
st.title("⚛️ Fizika fanidan testlar to'plami")
st.write("Savollarni eshitish uchun ovoz pleyeridan foydalaning va to'g'ri javobni tanlang.")

# 5 ta savol, 3 tadan varianti va to'g'ri javoblari
savollar = [
    {
        "id": 1,
        "savol": "Modda zarralarining tartibsiz issiqlik harakati o‘rtacha kinetik energiyasining o‘lchovi nima deyiladi?",
        "variantlar": ["Issiqlik miqdori", "Temperatura", "Ichki energiya"],
        "togri_javob": "Temperatura"
    },
    {
        "id": 2,
        "savol": "Xalqaro birliklar sistemasida (SI) temperaturaning asosiy birligi qaysi?",
        "variantlar": ["Selsiy darajasi (°C)", "Kelvin (K)", "Farengeyt (°F)"],
        "togri_javob": "Kelvin (K)"
    },
    {
        "id": 3,
        "savol": "Suyuqlikli termometrlarning ishlash prinsipi moddalarning qaysi xossasiga asoslangan?",
        "variantlar": ["Issiqlikdan kengayishiga", "Kimyoviy reaksiyaga kirishishiga", "Massasining ortishiga"],
        "togri_javob": "Issiqlikdan kengayishiga"
    },
    {
        "id": 4,
        "savol": "Xonadagi termometr 27°C temperaturani ko‘rsatmoqda. Ushbu ko‘rsatkich Kelvin shkalasida nechaga teng bo‘ladi?",
        "variantlar": ["246 K", "300 K", "273 K"],
        "togri_javob": "300 K"
    },
    {
        "id": 5,
        "savol": "Mutloq nol temperaturada modda zarralarining harakati qanday holatda bo‘ladi?",
        "variantlar": ["Tezligi maksimal darajaga yetadi", "Ilgarilanma harakati butunlay to‘xtaydi", "Zarralar parchalana boshlaydi"],
        "togri_javob": "Ilgarilanma harakati butunlay to‘xtaydi"
    }
]

# Test shakli (Forma)
with st.form(key='fizika_test_form'):
    foydalanuvchi_javoblari = {}
    
    for s in savollar:
        st.subheader(f"{s['id']}-savol:")
        st.write(s['savol'])
        
        # Audio fayl yo'li
        audio_path = f"audio_files/savol_{s['id']}.mp3"
        
        # Agar papkada audio fayl bo'lsa, pleerni chiqaradi
        if os.path.exists(audio_path):
            st.audio(audio_path, format='audio/mp3')
        else:
            st.warning(f"⚠️ audio_files papkasida 'savol_{s['id']}.mp3' fayli topilmadi!")
            
        # 3 tadan variantlar
        tanlov = st.radio("Javobingizni tanlang:", s['variantlar'], key=f"radio_{s['id']}")
        foydalanuvchi_javoblari[s['id']] = tanlov
        st.markdown("---")
        
    # Tekshirish tugmasi
    submit_button = st.form_submit_button(label="Natijani ko'rish")

# Natijani hisoblash qismi
if submit_button:
    ball = 0
    for s in savollar:
        if foydalanuvchi_javoblari[s['id']] == s['togri_javob']:
            ball += 1
            
    st.success(f"Tezkor natija: Siz 5 ta savoldan {ball} tasiga to'g'ri javob berdingiz! 🎉")
    if ball == 5:
        st.balloons() # Agar hamma savol to'g'ri bo'lsa, ekranda sharlar uchadi