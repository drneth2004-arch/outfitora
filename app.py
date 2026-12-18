
import streamlit as st
import random

st.set_page_config(
    page_title="OUTFITORA",
    page_icon="👗",
    layout="wide"
)

# Fashion app styling
st.markdown("""
<style>
.main {
    background-color: #fff9fc;
}
h1 {
    color: #b34d83;
    text-align: center;
}
h2, h3 {
    color: #a64d79;
}
.stButton>button {
    background-color: #b34d83;
    color: white;
    border-radius: 12px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("👗 OUTFITORA")
st.markdown(
    "<center>Your Personal AI Fashion Stylist ✨</center>",
    unsafe_allow_html=True
)
st.write("Discover your next perfect outfit!")

st.divider()

# User selections
st.header("✨ Create Your Look")

col1, col2 = st.columns(2)

with col1:
    occasion = st.selectbox(
        "🎉 Occasion",
        ["Casual", "Birthday Party", "Office",
         "University", "Travel", "Dinner Date",
         "Wedding", "Shopping"]
    )

    colour = st.selectbox(
        "🎨 Preferred Colour",
        ["Black", "White", "Blue", "Pink",
         "Red", "Green", "Purple", "Neutral",
         "Any colour"]
    )

with col2:
    weather = st.selectbox(
        "🌦️ Weather",
        ["Sunny", "Rainy", "Cold", "Windy"]
    )

    style = st.selectbox(
        "💖 Fashion Style",
        ["Minimalist", "Elegant", "Streetwear",
         "Classic", "Sporty", "Bohemian",
         "Chic", "Casual"]
    )

# Generate outfits
if st.button("✨ GENERATE MY OUTFIT"):

    outfits = {
        "Casual": [
            ("Relaxed Everyday Look",
             "Basic top + Straight jeans",
             "White sneakers", "Simple handbag"),
            ("Chic Casual Look",
             "Blouse + Wide-leg trousers",
             "Loafers", "Shoulder bag")
        ],
        "Birthday Party": [
            ("Birthday Glam",
             "Elegant dress + Light jacket",
             "Heels or dressy flats", "Small clutch"),
            ("Modern Party Look",
             "Stylish top + Tailored trousers",
             "Dressy shoes", "Statement earrings")
        ],
        "Office": [
            ("Professional Look",
             "Formal blouse + Tailored trousers",
             "Closed shoes", "Structured handbag"),
            ("Smart Office Look",
             "Blazer + Straight-leg pants",
             "Loafers", "Minimal watch")
        ],
        "University": [
            ("Campus Comfort",
             "Comfortable top + Jeans",
             "Sneakers", "Backpack"),
            ("Smart Student Look",
             "Shirt + Relaxed trousers",
             "Flats", "Tote bag")
        ],
        "Travel": [
            ("Travel Comfort",
             "Breathable top + Comfortable pants",
             "Walking sneakers", "Travel backpack"),
            ("Airport Chic",
             "Oversized shirt + Trousers",
             "Comfortable sneakers", "Crossbody bag")
        ],
        "Dinner Date": [
            ("Elegant Evening",
             "Elegant blouse + Midi skirt",
             "Flats or heels", "Small handbag"),
            ("Modern Evening",
             "Statement top + Tailored pants",
             "Dressy flats", "Simple jewellery")
        ],
        "Wedding": [
            ("Wedding Guest",
             "Elegant occasion dress",
             "Dressy sandals", "Clutch bag"),
            ("Classic Celebration",
             "Dressy blouse + Long skirt",
             "Elegant flats", "Delicate jewellery")
        ],
        "Shopping": [
            ("Shopping Comfort",
             "Casual top + Relaxed jeans",
             "Walking sneakers", "Crossbody bag"),
            ("Weekend Chic",
             "Stylish shirt + Wide-leg pants",
             "Flats", "Tote bag")
        ]
    }

    selected = random.choice(outfits[occasion])

    st.success("Your outfit inspiration is ready!")

    st.subheader("💗 Your Recommended Outfit")

    st.markdown(f"### {selected[0]}")

    st.write("**Occasion:**", occasion)
    st.write("**Colour preference:**", colour)
    st.write("**Weather:**", weather)
    st.write("**Style:**", style)

    st.markdown("### 👚 Outfit Combination")
    st.write(selected[1])

    st.markdown("### 👟 Shoes")
    st.write(selected[2])

    st.markdown("### 👜 Accessories")
    st.write(selected[3])

    st.info(
        "OUTFITORA tip: Choose breathable layers "
        "for warm weather and a suitable outer layer "
        "for rainy or cold weather."
    )

    # Image gallery
    st.subheader("📸 Fashion Inspiration Gallery")

    image_queries = {
        "Casual": "women casual everyday outfit fashion",
        "Birthday Party": "women elegant birthday party outfit",
        "Office": "women smart office fashion outfit",
        "University": "women university casual fashion outfit",
        "Travel": "women travel outfit fashion",
        "Dinner Date": "women elegant dinner outfit",
        "Wedding": "women wedding guest outfit",
        "Shopping": "women chic shopping outfit"
    }

    gallery_images = {
        "Casual": "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=700",
        "Birthday Party": "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=700",
        "Office": "https://images.unsplash.com/photo-1487222477894-8943e31ef7b2?w=700",
        "University": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?w=700",
        "Travel": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=700",
        "Dinner Date": "https://images.unsplash.com/photo-1539008835657-9e8e9680c956?w=700",
        "Wedding": "https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=700",
        "Shopping": "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=700"
    }

    st.image(
        gallery_images[occasion],
        caption=f"{occasion} fashion inspiration",
        use_container_width=True
    )

    st.caption(
        "Reference fashion photograph. "
        "It is inspiration, not an exact generated outfit."
    )

    st.subheader("🎨 Your Colour Choice")
    st.write(
        f"Try combining {colour} with complementary "
        "shades and accessories."
    )

    st.subheader("✨ Your Style")
    st.write(f"Your selected style: {style}")

# Digital wardrobe
st.divider()

st.header("👗 My Digital Wardrobe")

uploaded_files = st.file_uploader(
    "Upload pictures of your own clothes",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:
    st.success(
        f"You uploaded {len(uploaded_files)} clothing photos!"
    )

    cols = st.columns(3)

    for index, file in enumerate(uploaded_files):
        with cols[index % 3]:
            st.image(file, caption=file.name)

# About
st.divider()

st.header("💖 About OUTFITORA")

st.write("""
OUTFITORA is your personal fashion inspiration assistant.

Explore outfit ideas based on:
- Occasion
- Weather
- Colour preferences
- Personal fashion style

Discover new looks and express your creativity!
""")

st.caption("OUTFITORA 2.0 | AI Fashion Stylist")
