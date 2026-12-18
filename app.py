
import streamlit as st

st.set_page_config(
    page_title="OUTFITORA",
    page_icon="👗",
    layout="centered"
)

# SESSION STATE
if "name" not in st.session_state:
    st.session_state.name = ""
    

# DESIGN
st.markdown("""
<style>
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #fff5f9 !important;
    color: #333333 !important;
}

html, body, [class*="css"] {
    color: #333333 !important;
}

h1, h2, h3, h4, p, label,
.stMarkdown, .stText,
[data-testid="stWidgetLabel"] {
    color: #333333 !important;
}

input, textarea,
[data-baseweb="select"] > div {
    color: #333333 !important;
    background-color: white !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: #ad477b !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
}

.stButton > button p {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)


st.title("👗 OUTFITORA")
st.caption("YOUR PERSONAL AI FASHION STYLIST")
st.divider()

# PROFILE
if not st.session_state.name:

    st.header("Welcome to OUTFITORA 💗")
    name = st.text_input("Enter your name")

    if st.button("Continue ✨"):
        if name.strip():
            st.session_state.name = name.strip()
            st.rerun()
        else:
            st.warning("Please enter your name.")

else:

    st.success(f"Welcome, {st.session_state.name}! 💗")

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

    # RULE-BASED AI RECOMMENDATION ENGINE
        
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

    style_index = styles.index(style)
    weather_index = weathers.index(weather)
    colour_index = colours.index(colour)

    outfit_index = (
        style_index + weather_index + colour_index
    ) % len(outfits[occasion])

    top, bottom, shoes = outfits[occasion][outfit_index]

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
        "Sporty": "Choose comfortable, activewear-inspired layers.",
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
        "Neutral": "Combine beige, cream, brown and other neutral shades.",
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


        occasion_rules = {
            "Casual": ("Comfortable top", "Jeans", "Sneakers"),
            "Birthday Party": ("Stylish blouse", "Wide-leg trousers", "Heels or flats"),
            "Office": ("Formal shirt", "Tailored trousers", "Loafers"),
            "University": ("Casual shirt", "Straight-leg jeans", "Sneakers"),
            "Travel": ("Comfortable T-shirt", "Relaxed trousers", "Comfortable shoes"),
            "Dinner": ("Elegant blouse", "Tailored trousers", "Flats or heels"),
            "Wedding": ("Elegant dress", "Matching accessories", "Formal shoes"),
            "Shopping": ("Basic top", "Comfortable jeans", "Sneakers")
        }

        top, bottom, shoes = occasion_rules[occasion]

        style_rules = {
            "Elegant": "Add delicate jewellery and a structured handbag.",
            "Minimalist": "Keep accessories simple and use clean lines.",
            "Classic": "Choose timeless pieces and a neat handbag.",
            "Streetwear": "Add a relaxed jacket and sporty accessories.",
            "Sporty": "Choose comfortable activewear-inspired layers.",
            "Casual": "Keep the outfit relaxed and comfortable.",
            "Bohemian": "Try flowing layers and natural-looking accessories."
        }

        weather_rules = {
            "Sunny": "Choose breathable fabrics and sunglasses.",
            "Rainy": "Add a light waterproof jacket and suitable shoes.",
            "Cold": "Layer with a warm cardigan or coat.",
            "Windy": "Choose a light jacket and secure layers."
        }

        colour_rules = {
            "Black": "Use black as the main colour with a contrasting accent.",
            "White": "Build the outfit around white and soft complementary colours.",
            "Blue": "Combine blue with white or neutral shades.",
            "Pink": "Try pink with white, cream or denim.",
            "Red": "Balance red with black, white or neutral shades.",
            "Green": "Pair green with cream or beige.",
            "Neutral": "Combine beige, cream, brown and other neutral shades.",
            "Any colour": "Choose colours that complement each other."
        }

        return {
            "top": top,
            "bottom": bottom,
            "shoes": shoes,
            "style_tip": style_rules[style],
            "weather_tip": weather_rules[weather],
            "colour_tip": colour_rules[colour]
        }

    if st.button("✨ GENERATE MY AI OUTFIT"):

        st.session_state.result = recommend_outfit(
            occasion, weather, colour, style
        )

    # DISPLAY RESULTS
    if "result" in st.session_state:

        result = st.session_state.result

        st.divider()
        st.header("💖 Your AI Outfit Recommendation")

        st.subheader("Your outfit")

        st.write("👚 **Top / Main piece:**", result["top"])
        st.write("👖 **Bottom / Second piece:**", result["bottom"])
        st.write("👟 **Footwear:**", result["shoes"])

        st.subheader("✨ Personalised styling advice")

        st.write("🎨 **Colour:**", result["colour_tip"])
        st.write("🌦️ **Weather:**", result["weather_tip"])
        st.write("💎 **Style:**", result["style_tip"])

        st.success(
            "Your outfit recommendation is ready!"
        )

    st.divider()

    if st.button("Log out"):
        st.session_state.name = ""
        if "result" in st.session_state:
            del st.session_state.result
        st.rerun()
        
# ABOUT OUTFITORA
st.divider()

with st.expander("ℹ️ About OUTFITORA"):

    st.subheader("Our Mission 💗")

    st.write(
        "OUTFITORA is a smart fashion recommendation "
        "system that helps users discover outfit ideas "
        "based on their personal preferences."
    )

    st.subheader("Technology Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Rule-Based Expert System")

    st.subheader("How It Works")

    st.write("1. User selects an occasion.")
    st.write("2. User selects the weather.")
    st.write("3. User chooses a preferred colour.")
    st.write("4. User selects a fashion style.")
    st.write("5. The recommendation engine applies "
             "predefined fashion rules.")
    st.write("6. OUTFITORA displays a suggested outfit.")

    st.subheader("Future Improvements")

    st.write(
        "• Machine-learning-based recommendations"
        "\n• AI-generated outfit images"
        "\n• Personalised fashion suggestions"
    )


st.caption("OUTFITORA | AI FASHION STYLIST")
