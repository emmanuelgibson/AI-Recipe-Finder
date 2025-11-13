import sys
import types
import pickle
import pandas as pd
import os

fake_numeric = types.ModuleType("pandas.core.indexes.numeric")

class Int64Index(pd.Index):
    """Dummy Int64Index to satisfy old pickles"""
    pass

fake_numeric.Int64Index = Int64Index
sys.modules["pandas.core.indexes.numeric"] = fake_numeric

bad_path = os.path.join("data", "archive", "ingr_map.pkl")
fixed_path = os.path.join("data", "archive", "ingr_map_fixed.pkl")

with open(bad_path, "rb") as f:
    ingr_map = pickle.load(f)

with open(fixed_path, "wb") as f:
    pickle.dump(ingr_map, f)

print("✅ Fixed pickle saved successfully at:", fixed_path)
