
import streamlit as st

# ==================================================
# PAGE SETTINGS
# ==================================================

st.set_page_config(
    page_title="OUTFITORA | Fashion Stylist",
    page_icon="👗",
    layout="centered"
)

# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "profile": None,
    "result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# ELEGANT LUXURY DESIGN
# ==================================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background: #FFF9F6;
    color: #40343A;
}

/* Main layout */

.block-container {
    max-width: 850px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Main title */

h1 {
    color: #9D5275 !important;
    font-family: Georgia, serif !important;
    font-size: 3rem !important;
    letter-spacing: 2px;
}

/* Section headings */

h2, h3, h4 {
    color: #694653 !important;
    font-family: Georgia, serif !important;
}

/* Normal text */

p, label, li,
.stMarkdown,
[data-testid="stWidgetLabel"] {
    color: #51434A !important;
    font-size: 16px !important;
    line-height: 1.7 !important;
}

/* Input fields */

input, textarea {
    background: #FFFFFF !important;
    color: #40343A !important;
    border: 1px solid #E6CCD6 !important;
    border-radius: 10px !important;
}

/* Dropdown fields */

[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #40343A !important;
    border-color: #E6CCD6 !important;
    border-radius: 10px !important;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background: #A85F7D !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 46px;
    font-weight: 600 !important;
    letter-spacing: 0.5px;
    transition: 0.2s ease;
}

.stButton > button p,
.stFormSubmitButton > button p {
    color: #FFFFFF !important;
}

/* Dividers */

hr {
    border-color: #EBD9DF !important;
}

/* Expanders */

[data-testid="stExpander"] {
    background: #FFF1F4;
    border: 1px solid #EAD2DC;
    border-radius: 14px;
}

/* Alerts */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Captions */

.stCaption {
    color: #967784 !important;
    letter-spacing: 1px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# OUTFIT RECOMMENDATION ENGINE
# ==================================================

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


# ==================================================
# HEADER
# ==================================================

st.title("OUTFITORA")

st.caption("THE ART OF PERSONAL STYLE")

st.markdown(
    "<p style='color:#967784; letter-spacing:2px;'>"
    "ELEGANT • EFFORTLESS • UNIQUELY YOU"
    "</p>",
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# PROFILE CREATION
# ==================================================

if st.session_state.profile is None:

    st.header("Welcome to OUTFITORA")

    st.write(
        "Create your profile and begin your personal "
        "fashion styling experience."
    )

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

        submitted = st.form_submit_button(
            "CONTINUE ✨"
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


# ==================================================
# MAIN DASHBOARD
# ==================================================

else:

    profile = st.session_state.profile

    st.success(
        f"Welcome, {profile['name']}! 💗"
    )

    st.header("Your Fashion Profile")

    st.write("**Name:**", profile["name"])
    st.write("**Age:**", profile["age"])
    st.write("**Body shape:**", profile["body_shape"])
    st.write("**Skin tone:**", profile["skin_tone"])

    st.divider()

    st.header("Create Your Outfit")

    st.write(
        "Choose your preferences to discover "
        "your next outfit inspiration."
    )

    occasion = st.selectbox(
        "Occasion",
        [
            "Casual", "Birthday Party", "Office",
            "University", "Travel", "Dinner",
            "Wedding", "Shopping"
        ]
    )

    weather = st.selectbox(
        "Weather",
        ["Sunny", "Rainy", "Cold", "Windy"]
    )

    colour = st.selectbox(
        "Preferred colour",
        [
            "Black", "White", "Blue", "Pink",
            "Red", "Green", "Neutral", "Any colour"
        ]
    )

    style = st.selectbox(
        "Fashion style",
        [
            "Elegant", "Minimalist", "Classic",
            "Streetwear", "Sporty", "Casual",
            "Bohemian"
        ]
    )

    if st.button("GENERATE MY OUTFIT ✨"):

        st.session_state.result = recommend_outfit(
            occasion,
            weather,
            colour,
            style
        )

    # ==================================================
    # OUTFIT RESULTS
    # ==================================================

    if st.session_state.result:

        result = st.session_state.result

        st.divider()

        st.header("Your Outfit Inspiration")

        st.subheader("The Look")

        st.write("👚 **Top / Main piece:**", result["top"])

        st.write("👖 **Bottom / Second piece:**", result["bottom"])

        st.write("👟 **Footwear:**", result["shoes"])

        st.divider()

        st.subheader("Personal Styling Notes")

        st.write("**Colour harmony:**", result["colour_tip"])

        st.write("**Weather styling:**", result["weather_tip"])

        st.write("**Style details:**", result["style_tip"])

        st.success(
            "Your outfit inspiration is ready! 💗"
        )

    st.divider()

    if st.button("LOG OUT"):

        st.session_state.profile = None
        st.session_state.result = None

        st.rerun()


# ==================================================
# ABOUT OUTFITORA
# ==================================================

st.divider()

with st.expander("ABOUT OUTFITORA"):

    st.subheader("Our Mission")

    st.write(
        "OUTFITORA is a fashion recommendation system "
        "designed to make everyday styling easier "
        "and more enjoyable."
    )

    st.subheader("Technology")

    st.write("Python")
    st.write("Streamlit")
    st.write("Rule-Based Expert System")

    st.subheader("How It Works")

    st.write(
        "1. Create your fashion profile.\n"
        "2. Select an occasion.\n"
        "3. Choose the weather.\n"
        "4. Select your preferred colour.\n"
        "5. Choose your fashion style.\n"
        "6. Receive an outfit recommendation."
    )

    st.subheader("Future Possibilities")

    st.write(
        "• Machine-learning recommendations\n"
        "• AI-generated outfit images\n"
        "• Clothing recognition\n"
        "• More personalised styling features"
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown(
    """
    <div style="
        text-align:center;
        color:#A47B8C;
        padding:25px 0;
        letter-spacing:2px;
        font-size:12px;">
        OUTFITORA<br>
        THE ART OF PERSONAL STYLE
    </div>
    """,
    unsafe_allow_html=True
)
