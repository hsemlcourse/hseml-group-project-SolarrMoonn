import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Luxury Watch Price Predictor",
    page_icon="⌚",
    layout="centered"
)

st.title("Оценка стоимости люксовых часов")
st.markdown("Введите характеристики часов — модель предскажет рыночную цену на вторичном рынке.")

# Загружаем опции из API
try:
    opts = requests.get(f"{API_URL}/options", timeout=3).json()
    brands_resp = requests.get(f"{API_URL}/brands", timeout=3).json()
    all_brands = brands_resp["top_brands"] + ["Other (другой бренд)"]
    api_ok = True
except Exception:
    api_ok = False
    opts = {
        "mvmt": ["Automatic", "Manual winding", "Quartz", "Unknown"],
        "casem": ["Stainless Steel", "Yellow Gold", "White Gold", "Rose Gold",
                  "Titanium", "Platinum", "Ceramic", "Unknown"],
        "bracem": ["Stainless Steel", "Leather", "Rubber", "Yellow Gold",
                   "White Gold", "Titanium", "Fabric", "Unknown"],
        "sex": ["Men's watch/Unisex", "Women's watch", "Unknown"],
    }
    all_brands = [
        'Rolex', 'Omega', 'Patek Philippe', 'Audemars Piguet', 'Cartier',
        'IWC', 'Breitling', 'TAG Heuer', 'Panerai', 'Jaeger-LeCoultre',
        'Vacheron Constantin', 'Richard Mille', 'Hublot', 'A. Lange & Söhne',
        'Zenith', 'Other (другой бренд)'
    ]

if not api_ok:
    st.warning("API недоступен. Запустите `uvicorn main:app --reload` в папке deploy/")

st.divider()

col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox("Бренд", all_brands)
    if brand == "Other (другой бренд)":
        brand = st.text_input("Введите название бренда", value="Unknown")

    mvmt = st.selectbox("Тип механизма", opts["mvmt"])
    casem = st.selectbox("Материал корпуса", opts["casem"])

with col2:
    bracem = st.selectbox("Материал браслета", opts["bracem"])
    sex = st.selectbox("Для кого", opts["sex"])
    yop = st.number_input("Год производства", min_value=1900, max_value=2025, value=2010, step=1)

st.divider()

if st.button("Предсказать цену", use_container_width=True, type="primary"):
    payload = {
        "brand": brand,
        "mvmt": mvmt,
        "casem": casem,
        "bracem": bracem,
        "sex": sex,
        "yop": int(yop),
    }
    try:
        resp = requests.post(f"{API_URL}/predict", json=payload, timeout=5)
        result = resp.json()
        price = result["predicted_price_usd"]
        brand_grouped = result["brand_grouped"]

        st.success("Предсказание получено!")
        st.metric(
            label="Предсказанная рыночная цена",
            value=f"${price:,.0f} USD"
        )

        age = 2026 - yop
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Возраст часов", f"{age} лет")
        col_b.metric("Группа бренда", brand_grouped)
        col_c.metric("Винтаж", "Да" if age > 30 else "Нет")

    except Exception as e:
        st.error(f"Ошибка при обращении к API: {e}")

st.divider()