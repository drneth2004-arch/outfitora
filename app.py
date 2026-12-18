
import streamlit as st
import random
from PIL import Image

# PAGE SETTINGS
st.set_page_config(
    page_title="OUTFITORA",
    page_icon="👗",
    layout="wide"
)

# SESSION STATE
if "profile" not in st.session_state:
    st.session_state.profile = None

if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = {}

if "outfit" not in st.session_state:
    st.session_state.outfit = None

# DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #fff8fb;
    color: #333333;
}

[data-testid="stAppViewContainer"] {
    background-color: #fff8fb;
}

h1, h2, h3 {
    color: #ad477b !important;
}

p, label, .stMarkdown {
    color: #333333 !important;
}

[data-testid="stWidgetLabel"] {
    color: #333333 !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: #ad477b !important;
    color: white !important;
    border: none;
    border-radius: 12px;
    width: 100%;
    padding: 10px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #89345f !important;
    color: white !important;
}

[data-testid="stFileUploader"] {
    background-color: #fff0f6;
    border-radius: 12px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# LOGO
st.title("👗 OUTFITORA")
st.caption("YOUR PERSONAL AI WARDROBE STYLIST")

st.divider()

# PAGE 1: PROFILE
if st.session_state.profile is None:

    st.header("Welcome to OUTFITORA 💗")

    st.write(
        "Create your profile and discover outfit inspiration!"
    )

    with st.form("profile_form"):

        name = st.text_input("What is your name?")

        age = st.number_input(
            "Your age (optional)",
            min_value=13,
            max_value=100,
            value=18
        )

        body_shape = st.selectbox(
            "Body shape (optional)",
            [
                "Prefer not to say",
                "Hourglass",
                "Pear",
                "Apple",
                "Rectangle",
                "Inverted triangle"
            ]
        )

        skin_tone = st.selectbox(
            "Skin tone (optional)",
            [
                "Prefer not to say",
                "Fair",
                "Light",
                "Medium",
                "Deep"
            ]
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

# PAGE 2: DASHBOARD
else:

    profile = st.session_state.profile

    st.success(
        f"Welcome, {profile['name']}! 💗"
    )

    st.write(
        "Your wardrobe, your style, your creativity."
    )

    # UPLOAD CLOTHES
    
    # UPLOAD CLOTHES
    st.divider()

    st.header("📸 Upload Your Clothes")

    st.write("Upload one clothing photo at a time.")

    categories = [
        "Tops",
        "Bottoms",
        "Dresses",
        "Shoes",
        "Accessories"
    ]

    for category in categories:

        file = st.file_uploader(
            f"Upload your {category}",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=False,
            key=f"upload_{category}",
            max_upload_size=2
        )

        if file is not None:

            try:
                image = Image.open(file)
                image.thumbnail((700, 700))

                st.session_state.wardrobe[category] = {
                    "image": image.copy(),
                    "name": file.name
                }

                st.image(
                    image,
                    caption=category,
                    width=220
                )

            except Exception:
                st.warning("Please upload a valid image.")
    
    # DIGITAL WARDROBE
    st.divider()

    st.header("👚 My Digital Wardrobe")

    if st.session_state.wardrobe:

        for category, item in st.session_state.wardrobe.items():

            st.subheader(category)

            st.image(
                item["image"],
                caption=item["name"],
                width=220
            )

    else:

        st.info("Your wardrobe is empty. Upload some clothes first!")

    # OUTFIT PREFERENCES
    st.divider()

    st.header("✨ Create Your Outfit")

    occasion = st.selectbox(
        "Choose occasion",
        [
            "Casual",
            "Birthday Party",
            "Office",
            "University",
            "Travel",
            "Dinner",
            "Wedding",
            "Shopping"
        ]
    )

    weather = st.selectbox(
        "Choose weather",
        ["Sunny", "Rainy", "Cold", "Windy"]
    )

    colour = st.selectbox(
        "Choose preferred colour",
        [
            "Black",
            "White",
            "Blue",
            "Pink",
            "Red",
            "Green",
            "Neutral",
            "Any colour"
        ]
    )

    style = st.selectbox(
        "Choose your style",
        [
            "Elegant",
            "Minimalist",
            "Classic",
            "Streetwear",
            "Sporty",
            "Casual",
            "Bohemian"
        ]
    )

    # GENERATE OUTFIT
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

            st.session_state.outfit = None

            st.warning(
                "Please upload some clothes first!"
            )

    # OUTFIT RESULTS
    if st.session_state.outfit:

        result = st.session_state.outfit

        st.divider()

        st.header("💖 Your Outfit Inspiration")

        st.write(f"Occasion: {result['occasion']}")
        st.write(f"Weather: {result['weather']}")
        st.write(f"Colour: {result['colour']}")
        st.write(f"Style: {result['style']}")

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
            "your uploaded wardrobe!"
        )

        st.info(
            "AI clothing recognition and AI-generated "
            "outfit pictures are planned for the next upgrade."
        )

    # LOGOUT
    st.divider()

    if st.button("Log out"):

        st.session_state.profile = None
        st.session_state.wardrobe = {}
        st.session_state.outfit = None

        st.rerun()

    st.caption(
        "OUTFITORA 3.1 | Your Personal Wardrobe Stylist"
    )
