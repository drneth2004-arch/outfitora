
import streamlit as st
import random

st.set_page_config(
    page_title="OUTFITORA",
    page_icon="👗",
    layout="wide"
)

# Session settings
if "profile" not in st.session_state:
    st.session_state.profile = None

if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = {}

if "outfit" not in st.session_state:
    st.session_state.outfit = None

# Styling
st.markdown("""
<style>
.stApp {
    background-color: #fff8fb;
    color: #333333;
}

.stApp p, .stApp label,
.stApp span, .stApp div {
    color: #333333;
}

h1, h2, h3 {
    color: #ad477b !important;
}

.stButton button {
    background-color: #ad477b;
    color: white !important;
    border-radius: 12px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)
.stButton button {
    background-color: #ad477b;
    color: white;
    border-radius: 12px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Logo
st.title("👗 OUTFITORA")
st.caption("YOUR PERSONAL AI WARDROBE STYLIST")

# PAGE 1: PROFILE SETUP
if st.session_state.profile is None:

    st.divider()

    st.header("Welcome to OUTFITORA 💗")
    st.write("Let's create your personal fashion profile!")

    with st.form("profile_form"):

        name = st.text_input(
            "What is your name?"
        )

        age = st.number_input(
            "Your age",
            min_value=13,
            max_value=100,
            value=18
        )

        body_shape = st.selectbox(
            "Body shape (optional)",
            ["Prefer not to say", "Hourglass",
             "Pear", "Apple", "Rectangle", "Inverted triangle"]
        )

        skin_tone = st.selectbox(
            "Skin tone (optional)",
            ["Prefer not to say", "Fair",
             "Light", "Medium", "Deep"]
        )

        submitted = st.form_submit_button(
            "Continue ✨"
        )

        if submitted:
            if name.strip():
                st.session_state.profile = {
                    "name": name.strip(),
                    "age": age,
                    "body_shape": body_shape,
                    "skin_tone": skin_tone
                }
                st.rerun()
            else:
                st.warning("Please enter your name.")

# PAGE 2: PERSONAL DASHBOARD
else:

    profile = st.session_state.profile

    st.success(
        f"Welcome, {profile['name']}! 💗"
    )

    st.write(
        "Your wardrobe, your style, your creativity."
    )

    st.divider()

    # CLOTHING UPLOADS
    st.header("📸 Upload Your Clothes")

    st.write(
        "Build your digital wardrobe by uploading "
        "pictures of your clothing."
    )

    categories = [
        "Tops",
        "Bottoms",
        "Dresses",
        "Shoes",
        "Accessories"
    ]

    for category in categories:

        files = st.file_uploader(
            f"Upload your {category}",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            key=f"upload_{category}"
        )

        if files:
            st.session_state.wardrobe[category] = files

    # DISPLAY WARDROBE
    st.divider()
    st.header("👚 My Digital Wardrobe")

    for category, files in st.session_state.wardrobe.items():

        st.subheader(category)

        cols = st.columns(3)

        for index, file in enumerate(files):
            with cols[index % 3]:
                st.image(
                    file,
                    caption=file.name,
                    use_container_width=True
                )

    # OUTFIT PREFERENCES
    st.divider()
    st.header("✨ Create Your Outfit")

    occasion = st.selectbox(
        "Choose occasion",
        ["Casual", "Birthday Party", "Office",
         "University", "Travel", "Dinner",
         "Wedding", "Shopping"]
    )

    weather = st.selectbox(
        "Choose weather",
        ["Sunny", "Rainy", "Cold", "Windy"]
    )

    colour = st.selectbox(
        "Choose preferred colour",
        ["Black", "White", "Blue", "Pink",
         "Red", "Green", "Neutral", "Any colour"]
    )

    style = st.selectbox(
        "Choose your style",
        ["Elegant", "Minimalist", "Classic",
         "Streetwear", "Sporty", "Casual",
         "Bohemian"]
    )

    if st.button("✨ GENERATE MY OUTFIT"):

        wardrobe = st.session_state.wardrobe

        available = {
            category: files
            for category, files in wardrobe.items()
            if files
        }

        outfit = {}

        if "Dresses" in available:
            outfit["Dress"] = random.choice(
                available["Dresses"]
            )

        else:
            if "Tops" in available:
                outfit["Top"] = random.choice(
                    available["Tops"]
                )

            if "Bottoms" in available:
                outfit["Bottom"] = random.choice(
                    available["Bottoms"]
                )

        if "Shoes" in available:
            outfit["Shoes"] = random.choice(
                available["Shoes"]
            )

        if "Accessories" in available:
            outfit["Accessory"] = random.choice(
                available["Accessories"]
            )

        if outfit:
            st.session_state.outfit = {
                "items": outfit,
                "occasion": occasion,
                "weather": weather,
                "colour": colour,
                "style": style
            }
        else:
            st.warning(
                "Please upload some clothes first!"
            )

    # OUTFIT RESULTS
    if st.session_state.outfit:

        result = st.session_state.outfit

        st.divider()
        st.header("💖 Your Outfit Inspiration")

        st.write(
            f"Occasion: {result['occasion']}"
        )
        st.write(
            f"Weather: {result['weather']}"
        )
        st.write(
            f"Colour preference: {result['colour']}"
        )
        st.write(
            f"Style: {result['style']}"
        )

        cols = st.columns(3)

        for index, (category, file) in enumerate(
            result["items"].items()
        ):
            with cols[index % 3]:
                st.image(
                    file,
                    caption=category,
                    use_container_width=True
                )

        st.success(
            "Your outfit has been created using "
            "items from your wardrobe!"
        )

        st.info(
            "AI clothing recognition and AI-generated "
            "outfit visuals will be added in the next upgrade."
        )

    # LOGOUT
    st.divider()

    if st.button("Log out"):
        st.session_state.profile = None
        st.session_state.wardrobe = {}
        st.session_state.outfit = None
        st.rerun()

    st.caption("OUTFITORA 3.0 | Personal AI Wardrobe Stylist")
