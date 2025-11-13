import streamlit as st
import pandas as pd
import pickle
import os

# ------------------------------------------------------------
# Load Data
# ------------------------------------------------------------
@st.cache_data
def load_data():
    data_path = os.path.join("data", "archive", "RAW_recipes.csv")
    recipes = pd.read_csv(data_path)
    return recipes

@st.cache_data
def load_ingredient_map():
    try:
        with open(os.path.join("data", "archive", "ingr_map_fixed.pkl"), "rb") as f:
            ingr_map = pickle.load(f)
    except Exception as e:
        st.warning(f"⚠️ Could not load ingr_map_fixed.pkl ({e}). Using an empty ingredient map.")
        ingr_map = {}
    return ingr_map


# ------------------------------------------------------------
# Ingredient Emoji Map (international)
# ------------------------------------------------------------
INGREDIENT_EMOJI_MAP = {
    # Vegetables
    "onion": "🧅", "garlic": "🧄", "tomato": "🍅", "carrot": "🥕", "potato": "🥔",
    "broccoli": "🥦", "cabbage": "🥬", "cauliflower": "🥦", "spinach": "🥬",
    "mushroom": "🍄", "pepper": "🌶️", "chili": "🌶️", "ginger": "🫚",
    "cucumber": "🥒", "lettuce": "🥬", "corn": "🌽", "pumpkin": "🎃",
    "eggplant": "🍆", "zucchini": "🥒", "pea": "🫛", "okra": "🫛",
    "turnip": "🌰", "celery": "🌿",
    # Fruits
    "apple": "🍎", "banana": "🍌", "orange": "🍊", "lemon": "🍋", "lime": "🍋",
    "strawberry": "🍓", "blueberry": "🫐", "grape": "🍇", "mango": "🥭",
    "watermelon": "🍉", "pineapple": "🍍", "pear": "🍐", "peach": "🍑",
    "cherry": "🍒", "coconut": "🥥", "avocado": "🥑", "kiwi": "🥝",
    "pomegranate": "🍎",
    # Meats
    "chicken": "🍗", "mutton": "🍖", "lamb": "🍖", "beef": "🥩", "pork": "🥓",
    "bacon": "🥓", "ham": "🍖", "sausage": "🌭", "goat": "🍖",
    # Seafood
    "fish": "🐟", "salmon": "🐟", "tuna": "🐟", "shrimp": "🦐",
    "crab": "🦀", "lobster": "🦞", "squid": "🦑", "octopus": "🐙",
    # Spices
    "salt": "🧂", "pepper": "🌶️", "cinnamon": "🪵", "turmeric": "🧡",
    "cumin": "🌾", "coriander": "🌿", "basil": "🌿", "oregano": "🌿",
    "thyme": "🌿", "rosemary": "🌿", "paprika": "🌶️", "mustard": "🌾",
    "vinegar": "🧴", "soy sauce": "🧴", "curry powder": "🍛", "bay leaf": "🍃",
    "wasabi": "🌶️", "saffron": "🧡",
    # Dairy & Eggs
    "egg": "🥚", "milk": "🥛", "cheese": "🧀", "butter": "🧈",
    "cream": "🥛", "yogurt": "🍶", "paneer": "🧀", "ghee": "🧈",
    # Grains
    "rice": "🍚", "bread": "🍞", "flour": "🌾", "pasta": "🍝",
    "noodles": "🍜", "oats": "🌾", "tortilla": "🌮", "roti": "🥙",
    # Legumes & Nuts
    "bean": "🫘", "lentil": "🫘", "chickpea": "🫘", "peanut": "🥜",
    "cashew": "🥜", "almond": "🌰", "walnut": "🌰",
    # Sweets
    "sugar": "🍬", "honey": "🍯", "chocolate": "🍫", "vanilla": "🌸",
    # Beverages
    "tea": "🍵", "coffee": "☕", "juice": "🧃", "water": "💧",
}

def get_emoji_for_ingredient(ingredient: str) -> str:
    if not isinstance(ingredient, str):
        return ""
    key = ingredient.lower().strip()
    for word, emoji in INGREDIENT_EMOJI_MAP.items():
        if word in key:
            return emoji
    return ""


# ------------------------------------------------------------
# Streamlit Setup
# ------------------------------------------------------------
st.set_page_config(page_title="AI Recipe Finder 🍽️", layout="wide")

# CSS Styling (Mobile Optimized)
st.markdown("""<style>
:root {
    --aurora1: #a4508b;
    --aurora3: #0a84ff;
}
html, body, [data-testid="stAppViewContainer"] {margin: 0; padding: 0; overflow-x: hidden;}
.main { max-width: 800px; margin: auto; padding: 1rem; }
h1, h2, h3, p, span, div { word-wrap: break-word; }
h1 { font-size: clamp(1.6rem, 6vw, 2.6rem); }
h2 { font-size: clamp(1.3rem, 4vw, 2rem); }
h3 { font-size: clamp(1.1rem, 3vw, 1.4rem); }
@keyframes fadeUp { from {opacity:0;transform:translateY(15px);} to {opacity:1;transform:translateY(0);} }
@keyframes fadeIn { from {opacity:0;transform:translateY(-5px);} to {opacity:1;transform:translateY(0);} }
.main-title {
    font-size:46px;font-weight:800;margin-bottom:0px;
    background:linear-gradient(90deg,var(--aurora1),var(--aurora3));
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.tagline { font-size:18px;font-weight:500;margin-top:-10px;animation:fadeIn 2s ease-in-out forwards; }
.author-name {font-weight:600;background:linear-gradient(90deg,#ff00cc,#7928ca);
-webkit-background-clip:text;-webkit-text-fill-color:transparent;display:inline-block;}
.section-card {
    border-radius:14px;padding:18px 25px;margin-top:30px;
    background:linear-gradient(135deg,rgba(164,80,139,0.08),rgba(10,132,255,0.08));
    border-left:5px solid var(--aurora1);animation:fadeUp 0.8s ease-in-out;
}
.section-card:hover {transform:translateY(-3px);
 box-shadow:0 0 30px rgba(164,80,139,0.3),0 0 40px rgba(10,132,255,0.3);}
.section-card h3 {
 font-weight:700;margin-bottom:10px;font-size:22px;
 background:linear-gradient(90deg,var(--aurora1),var(--aurora3));
 -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.ingredient-tag {
 display:inline-block;margin:5px;padding:8px 14px;border-radius:20px;
 background:linear-gradient(90deg,rgba(164,80,139,0.15),rgba(10,132,255,0.15));
 border:1px solid rgba(255,255,255,0.1);
 color:var(--ingredient-text);font-weight:500;
 transition:all 0.3s ease;
}
.ingredient-tag:hover {
 background:linear-gradient(90deg,var(--aurora1),var(--aurora3));
 color:white;transform:scale(1.05);
}
@media (prefers-color-scheme: dark) { :root { --ingredient-text:#f1eaff; } }
@media (prefers-color-scheme: light) {
 :root { --ingredient-text:#1c0032; }
 .ingredient-tag {
   border:1px solid rgba(0,0,0,0.1);
   background:linear-gradient(90deg,rgba(255,240,250,0.6),rgba(230,245,255,0.6));
 }
}
.step-card {margin:10px 0;padding:10px 15px;border-radius:10px;
 background:rgba(255,255,255,0.06);box-shadow:0 0 10px rgba(10,132,255,0.1);
 transition:transform 0.3s ease,box-shadow 0.3s ease;}
.step-card:hover {transform:translateX(5px);
 box-shadow:0 0 15px rgba(164,80,139,0.3),0 0 20px rgba(10,132,255,0.3);}
.step-number {
 display:inline-block;background:linear-gradient(90deg,var(--aurora1),var(--aurora3));
 color:white;border-radius:50%;padding:5px 10px;margin-right:10px;font-weight:bold;
}
</style>""", unsafe_allow_html=True)

# ------------------------------------------------------------
# Header
# ------------------------------------------------------------
st.markdown("""
<h1 class="main-title" style="text-align:center;">🍳 AI Recipe Finder</h1>
<p class="tagline" style="text-align:center;">Made with ❤️ by <span class="author-name">Emmanuel Gibson</span></p>
<hr style="border:1px solid #ddd; margin-top:-5px;">
""", unsafe_allow_html=True)

recipes = load_data()
ingr_map = load_ingredient_map()

st.markdown(f"""
<div style="background: linear-gradient(90deg, #a4508b, #0a84ff);
 color: white; padding: 12px; border-radius: 8px;
 text-align: center; font-size: 18px; font-weight: 600;">
📊 Total Recipes in Dataset: {len(recipes):,}
</div>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# Search Bars
# ------------------------------------------------------------
st.markdown("<h3>🔍 Search Recipes by Name</h3>", unsafe_allow_html=True)
search_query = st.text_input("Search by an ingredient or recipe name (e.g., chicken or Chicken Soup):")

st.markdown("<h3 style='margin-top:25px;'>🧠 Smart Ingredients Suggestion</h3>", unsafe_allow_html=True)
ingredient_input = st.text_input("Enter ingredients (comma-separated):", placeholder="e.g., chicken, garlic, onion")
st.caption("💡 Enter ingredients separated by commas to get smarter recipe suggestions.")

if ingredient_input.strip():
    num_results = st.slider("Number of smart suggestions to display", 5, 50, 10, step=5)
else:
    num_results = 10

# ------------------------------------------------------------
# Recipe Search
# ------------------------------------------------------------
if search_query:
    filtered = recipes[recipes['name'].str.contains(search_query, case=False, na=False)]
    if not filtered.empty:
        selected_recipe = st.selectbox("Select a recipe:", filtered['name'].tolist())
        if selected_recipe:
            recipe_data = filtered[filtered['name'] == selected_recipe].iloc[0]
            st.markdown(f"""
            <div class="section-card"><h3>Recipe Details</h3>
            <b>Name:</b> {recipe_data['name']}<br>
            <b>Description:</b> {recipe_data.get('description', 'No description available.')}</div>
            """, unsafe_allow_html=True)

            if isinstance(recipe_data.get('ingredients'), str):
                ingr_list = recipe_data['ingredients'].strip("[]").replace("'", "").split(",")
                ingr_html = "".join([
                    f"<span class='ingredient-tag'>{ing.strip().capitalize()}{' ' + get_emoji_for_ingredient(ing) if get_emoji_for_ingredient(ing) else ''}</span>"
                    for ing in ingr_list
                ])
                st.markdown(f"<div class='section-card'><h3>Ingredients</h3>{ingr_html}</div>", unsafe_allow_html=True)

            if isinstance(recipe_data.get('steps'), str):
                steps_list = recipe_data['steps'].strip("[]").replace("'", "").split(",")
                steps_html = "".join([
                    f"<div class='step-card'><span class='step-number'>{i+1}</span>{step.strip().capitalize()}</div>"
                    for i, step in enumerate(steps_list)
                ])
                st.markdown(f"<div class='section-card'><h3>Preparation Method</h3>{steps_html}</div>", unsafe_allow_html=True)

            if isinstance(recipe_data.get("nutrition"), str):
                try:
                    values = eval(recipe_data["nutrition"])
                    labels = ["🔥 Calories","🥑 Total Fat (g)","🍬 Sugar (g)","🧂 Sodium (mg)",
                              "💪 Protein (g)","🧈 Saturated Fat (g)","🌾 Carbohydrates (g)"]
                    nutrition_html = "".join([f"<b>{k}:</b> {v}<br>" for k,v in zip(labels, values)])
                    st.markdown(f"<div class='section-card'><h3>Nutrition Info</h3>{nutrition_html}</div>", unsafe_allow_html=True)
                except Exception:
                    st.warning("⚠️ Nutrition info not available.")
    else:
        st.warning("No recipes found for that name.")

# ------------------------------------------------------------
# Smart Ingredient Suggestions
# ------------------------------------------------------------
if ingredient_input:
    user_ingredients = [ing.strip().lower() for ing in ingredient_input.split(",") if ing.strip()]
    if user_ingredients:
        temp = recipes.copy()
        temp["match_count"] = temp["ingredients"].apply(
            lambda x: sum(1 for ing in user_ingredients if isinstance(x, str) and ing in x.lower())
        )
        suggested = temp[temp["match_count"] > 0].sort_values("match_count", ascending=False).head(num_results)
        if not suggested.empty:
            st.success(f"✨ Found {len(suggested)} matching recipes!")
            for _, row in suggested.iterrows():
                with st.expander(f"🍲 {row['name']} ({row['match_count']} matches)"):
                    st.write(f"**Description:** {row.get('description','No description available.')}")
                    if isinstance(row.get('ingredients'), str):
                        ingr_list = row['ingredients'].strip("[]").replace("'", "").split(",")
                        ingr_html = "".join([
                            f"<span class='ingredient-tag'>{ing.strip().capitalize()}{' ' + get_emoji_for_ingredient(ing) if get_emoji_for_ingredient(ing) else ''}</span>"
                            for ing in ingr_list
                        ])
                        st.markdown(f"<div class='section-card'><h3>Ingredients</h3>{ingr_html}</div>", unsafe_allow_html=True)
                    if isinstance(row.get('steps'), str):
                        steps_list = row['steps'].strip("[]").replace("'", "").split(",")
                        steps_html = "".join([
                            f"<div class='step-card'><span class='step-number'>{i+1}</span>{step.strip().capitalize()}</div>"
                            for i, step in enumerate(steps_list)
                        ])
                        st.markdown(f"<div class='section-card'><h3>Preparation Method</h3>{steps_html}</div>", unsafe_allow_html=True)
                    if isinstance(row.get("nutrition"), str):
                        try:
                            values = eval(row["nutrition"])
                            labels = ["🔥 Calories","🥑 Total Fat (g)","🍬 Sugar (g)","🧂 Sodium (mg)",
                                      "💪 Protein (g)","🧈 Saturated Fat (g)","🌾 Carbohydrates (g)"]
                            nutrition_html = "".join([f"<b>{k}:</b> {v}<br>" for k,v in zip(labels, values)])
                            st.markdown(f"<div class='section-card'><h3>Nutrition Info</h3>{nutrition_html}</div>", unsafe_allow_html=True)
                        except Exception:
                            st.warning("⚠️ Nutrition info not available for this recipe.")
        else:
            st.warning("No matching recipes found for those ingredients.")
