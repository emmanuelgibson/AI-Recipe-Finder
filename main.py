import pandas as pd
import pickle
import sys
import types
import os

# --- Load datasets ---
recipes_path = os.path.join("data", "archive", "RAW_recipes.csv")
interactions_path = os.path.join("data", "archive", "RAW_interactions.csv")

recipes = pd.read_csv(recipes_path)
interactions = pd.read_csv(interactions_path)

print("✅ Datasets loaded successfully!")
print("Recipes shape:", recipes.shape)
print("Interactions shape:", interactions.shape)

print("\nPreview of recipes:")
print(recipes.head())

# --- Load the pickle safely (handles legacy pandas) ---
ingr_map_path = os.path.join("data", "archive", "ingr_map_fixed.pkl")

with open(ingr_map_path, "rb") as f:
    try:
        ingr_map = pickle.load(f)
    except ModuleNotFoundError:
        pd_core_indexes_numeric = types.ModuleType("pandas.core.indexes.numeric")
        sys.modules["pandas.core.indexes.numeric"] = pd_core_indexes_numeric

        class Int64Index(pd.Index):
            pass

        pd_core_indexes_numeric.Int64Index = Int64Index
        pd_core_indexes_numeric.Index = pd.Index

        f.seek(0)
        ingr_map = pickle.load(f)

print("\n✅ Ingredient map loaded successfully!")
print(f"Total ingredients: {len(ingr_map)}")

print("\nSample ingredients mapping:")
print(list(ingr_map.items())[:5])
