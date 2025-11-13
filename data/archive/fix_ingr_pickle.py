# fix_ingr_pickle.py
import sys
import types
import pickle
import pandas as pd

# --- Step 1: create a fake pandas.core.indexes.numeric module ---
fake_numeric = types.ModuleType("pandas.core.indexes.numeric")

class Int64Index(pd.Index):
    """Dummy Int64Index to satisfy old pickles"""
    pass

fake_numeric.Int64Index = Int64Index
sys.modules["pandas.core.indexes.numeric"] = fake_numeric

# --- Step 2: Define paths ---
bad_path = r"G:\New folder\recipe maker\data\archive\ingr_map.pkl"
fixed_path = r"G:\New folder\recipe maker\data\archive\ingr_map_fixed.pkl"

# --- Step 3: Load & re-save safely ---
with open(bad_path, "rb") as f:
    ingr_map = pickle.load(f)

with open(fixed_path, "wb") as f:
    pickle.dump(ingr_map, f)

print("✅ Fixed pickle saved successfully at:", fixed_path)
