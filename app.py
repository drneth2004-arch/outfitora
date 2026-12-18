
import streamlit as st
import random

st.set_page_config(
    page_title="OUTFITORA",
    page_icon="👗",
    layout="wide"
)

st.title("👗 OUTFITORA")
st.subheader("Your AI Fashion Assistant")
st.write("Discover outfits that match your occasion, weather and personal style!")

st.divider()

st.header("✨ Find Your Outfit")

occasion = st.selectbox(
    "Choose your occasion",
    ["Casual", "Party", "Office", "University", "Travel"]
)

weather = st.selectbox(
    "Choose the weather",
    ["Sunny", "Rainy", "Cold"]
)

style = st.selectbox(
    "Choose your style",
    ["Minimalist", "Elegant", "Streetwear", "Classic", "Sporty"]
)

colour = st.selectbox(
    "Choose your preferred colour",
    ["Black", "White", "Blue", "Pink", "Neutral", "Any colour"]
)

if st.button("✨ Generate My Outfit"):
    outfits = {
        "Casual": {
            "Sunny": "T-shirt + Jeans + Sneakers",
            "Rainy": "Comfortable top + Jeans + Rain jacket",
            "Cold": "Sweater + Jeans + Boots"
        },
        "Party": {
            "Sunny": "Summer outfit + Comfortable sandals",
            "Rainy": "Stylish top + Trousers + Jacket",
            "Cold": "Elegant outfit + Warm coat"
        },
        "Office": {
            "Sunny": "Formal shirt + Trousers + Flats",
            "Rainy": "Blouse + Formal trousers + Closed shoes",
            "Cold": "Sweater + Formal trousers + Coat"
        },
        "University": {
            "Sunny": "Casual top + Jeans + Sneakers",
            "Rainy": "T-shirt + Trousers + Light jacket",
            "Cold": "Hoodie + Jeans + Sneakers"
        },
        "Travel": {
            "Sunny": "Comfortable top + Trousers + Sneakers",
            "Rainy": "Layered outfit + Waterproof jacket",
            "Cold": "Warm sweater + Trousers + Boots"
        }
    }

    st.success("Your OUTFITORA recommendation is ready!")

    st.write("**Occasion:**", occasion)
    st.write("**Weather:**", weather)
    st.write("**Style:**", style)
    st.write("**Colour:**", colour)
    st.subheader("Your suggested outfit:")
    st.write(outfits[occasion][weather])

st.divider()

st.header("📸 My Digital Wardrobe")

uploaded_files = st.file_uploader(
    "Upload photos of your clothes",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    st.success(f"You uploaded {len(uploaded_files)} clothing photo(s)!")

    for file in uploaded_files:
        st.image(file, caption=file.name, width=200)

st.divider()

st.header("💖 About OUTFITORA")
st.write(
    "OUTFITORA is an AI fashion assistant project "
    "designed to help people explore outfit ideas "
    "using occasion, weather, style and colour preferences."
)

st.caption("OUTFITORA | AI Fashion Assistant")
