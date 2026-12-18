
import streamlit as st

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="OUTFITORA",
    page_icon="👗",
    layout="centered"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "profile": None,
    "result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #fff5f9;
    color: #333333;
}

h1, h2, h3, h4, p, label,
.stMarkdown, [data-testid="stWidgetLabel"] {
    color: #333333 !important;
}

.stButton > button {
    background-color: #ad477b;
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button p {
    color: white !important;
}

input, textarea,
[data-baseweb="select"] > div {
    background-color: white !important;
    color: #333333 !important;
}

[data-testid="stForm"] {
    background-color: #fff5f9;
    border: 1px solid #f1c6dc;
    border-radius: 15px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- OUTFIT RECOMMENDATION ENGINE ----------------

def recommend_outfit(occasion, weather, colour, style):

    outfits = {
        "Casual": [
            ("Basic T-shirt", "Straight-leg jeans", "White sneakers"),
            ("Casual blouse", "Wide-leg trousers", "Flat sandals"),
            ("Oversized shirt", "Denim jeans", "Canvas shoes")
        ],

        "Birthday Party": [
            ("Satin blouse", "Wide-leg trousers", "Elegant heels"),
            ("Party top", "Midi skirt", "Strappy sandals"),
            ("Stylish dress", "Matching accessories", "Flats")
        ],

        "Office": [
            ("Formal shirt", "Tailored trousers", "Loafers"),
            ("Smart blouse", "Pencil skirt", "Formal flats"),
            ("Blazer", "Straight-leg trousers", "Closed-toe shoes")
        ],

        "University": [
            ("Casual shirt", "Straight-leg jeans", "Sneakers"),
            ("Comfortable blouse", "Relaxed trousers", "Flat shoes"),
            ("Basic top", "Denim skirt", "Canvas shoes")
        ],

        "Travel": [
            ("Comfortable T-shirt", "Jogger trousers", "Walking shoes"),
            ("Relaxed shirt", "Stretch trousers", "Sneakers"),
            ("Cotton top", "Comfortable jeans", "Flat shoes")
        ],

        "Dinner": [
            ("Elegant blouse", "Tailored trousers", "Heels or flats"),
            ("Satin top", "Midi skirt", "Elegant sandals"),
            ("Classic dress", "Simple accessories", "Flats")
        ],

        "Wedding": [
            ("Elegant dress", "Matching accessories", "Formal shoes"),
            ("Dressy blouse", "Long skirt", "Elegant sandals"),
            ("Classic occasion dress", "Delicate jewellery", "Heels or flats")
        ],

        "Shopping": [
            ("Basic top", "Comfortable jeans", "Sneakers"),
            ("Casual blouse", "Wide-leg trousers", "Flat sandals"),
            ("Oversized T-shirt", "Denim shorts", "Comfortable shoes")
        ]
    }

    styles = [
        "Elegant", "Minimalist", "Classic",
        "Streetwear", "Sporty", "Casual", "Bohemian"
    ]

    weathers = ["Sunny", "Rainy", "Cold", "Windy"]

    colours = [
        "Black", "White", "Blue", "Pink",
        "Red", "Green", "Neutral", "Any colour"
    ]

    index = (
        styles.index(style)
        + weathers.index(weather)
        + colours.index(colour)
    ) % 3

    top, bottom, shoes = outfits[occasion][index]

    weather_tips = {
        "Sunny": "Choose breathable fabrics and sunglasses.",
        "Rainy": "Add a light waterproof jacket and suitable shoes.",
        "Cold": "Layer with a warm cardigan or coat.",
        "Windy": "Choose a light jacket and secure layers."
    }

    style_tips = {
        "Elegant": "Add delicate jewellery and a structured handbag.",
        "Minimalist": "Keep accessories simple and use clean lines.",
        "Classic": "Choose timeless pieces and a neat handbag.",
        "Streetwear": "Try a relaxed jacket and sporty accessories.",
        "Sporty": "Choose comfortable activewear-inspired layers.",
        "Casual": "Keep the outfit relaxed and comfortable.",
        "Bohemian": "Try flowing layers and natural-looking accessories."
    }

    colour_tips = {
        "Black": "Try black with a contrasting accent colour.",
        "White": "Combine white with cream or soft complementary shades.",
        "Blue": "Combine blue with white or neutral shades.",
        "Pink": "Try pink with white, cream or denim.",
        "Red": "Balance red with black, white or neutral shades.",
        "Green": "Pair green with cream or beige.",
        "Neutral": "Combine beige, cream and brown.",
        "Any colour": "Choose colours that complement each other."
    }

    return {
        "top": top,
        "bottom": bottom,
        "shoes": shoes,
        "weather_tip": weather_tips[weather],
        "style_tip": style_tips[style],
        "colour_tip": colour_tips[colour]
    }


# ---------------- HEADER ----------------

st.title("👗 OUTFITORA")
st.caption("YOUR PERSONAL AI FASHION STYLIST")
st.divider()


# ---------------- PROFILE CREATION ----------------

if st.session_state.profile is None:

    st.header("Welcome to OUTFITORA 💗")

    st.write("Let's create your fashion profile!")

    with st.form("profile_form"):

        name = st.text_input("Your name")

        age = st.number_input(
            "Your age",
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
                "Inverted Triangle"
            ]
        )

        skin_tone = st.selectbox(
            "Skin tone (optional)",
            [
                "Prefer not to say",
                "Fair",
                "Light",
                "Medium",
                "Tan",
                "Deep"
            ]
        )

        submitted = st.form_submit_button("Continue ✨")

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


# ---------------- MAIN DASHBOARD ----------------

else:

    profile = st.session_state.profile

    st.success(f"Welcome, {profile['name']}! 💗")

    st.subheader("Your Fashion Profile")

    st.write("👤 **Name:**", profile["name"])
    st.write("🎂 **Age:**", profile["age"])
    st.write("👗 **Body shape:**", profile["body_shape"])
    st.write("🎨 **Skin tone:**", profile["skin_tone"])

    st.divider()

    st.header("✨ Create Your Outfit")

    occasion = st.selectbox(
        "Choose occasion",
        [
            "Casual", "Birthday Party", "Office",
            "University", "Travel", "Dinner",
            "Wedding", "Shopping"
        ]
    )

    weather = st.selectbox(
        "Choose weather",
        ["Sunny", "Rainy", "Cold", "Windy"]
    )

    colour = st.selectbox(
        "Choose preferred colour",
        [
            "Black", "White", "Blue", "Pink",
            "Red", "Green", "Neutral", "Any colour"
        ]
    )

    style = st.selectbox(
        "Choose your style",
        [
            "Elegant", "Minimalist", "Classic",
            "Streetwear", "Sporty", "Casual",
            "Bohemian"
        ]
    )

    if st.button("✨ GENERATE MY AI OUTFIT"):

        st.session_state.result = recommend_outfit(
            occasion,
            weather,
            colour,
            style
        )

    # ---------------- RESULTS ----------------

    if st.session_state.result:

        result = st.session_state.result

        st.divider()

        st.header("💖 Your Outfit Recommendation")

        st.subheader("Your outfit")

        st.write("👚 **Top / Main piece:**", result["top"])
        st.write("👖 **Bottom / Second piece:**", result["bottom"])
        st.write("👟 **Footwear:**", result["shoes"])

        st.subheader("✨ Styling Advice")

        st.write("🎨 **Colour:**", result["colour_tip"])
        st.write("🌦️ **Weather:**", result["weather_tip"])
        st.write("💎 **Style:**", result["style_tip"])

        st.success("Your outfit recommendation is ready! 💗")

    st.divider()

    if st.button("Log out"):

        st.session_state.profile = None
        st.session_state.result = None

        st.rerun()


# ---------------- ABOUT SECTION ----------------

st.divider()

with st.expander("ℹ️ About OUTFITORA"):

    st.subheader("Our Mission 💗")

    st.write(
        "OUTFITORA is a fashion recommendation system "
        "designed to help users discover outfit ideas "
        "based on their preferences."
    )

    st.subheader("Technology Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Rule-Based Expert System")

    st.subheader("How It Works")

    st.write("1. Create a fashion profile.")
    st.write("2. Select an occasion.")
    st.write("3. Choose the weather.")
    st.write("4. Select a preferred colour.")
    st.write("5. Choose a fashion style.")
    st.write("6. Generate an outfit recommendation.")

    st.subheader("Future Improvements")

    st.write(
        "• Machine learning recommendations\n"
        "• AI-generated outfit images\n"
        "• Advanced fashion recognition"
    )


st.caption("OUTFITORA | AI FASHION STYLIST")
