import pandas as pd
import numpy as np

print(f"Pandas version: {pd.__version__}")

df = pd.DataFrame({'A': [1, 2], 'Prediction': [3, 4]})
print("DataFrame created:")
print(df)

print("\nAttempting: df.drop(['Prediction'], 1)")
try:
    df.drop(['Prediction'], 1)
    print("Success: drop(['Prediction'], 1) worked (unexpected for newer pandas)")
except TypeError as e:
    print(f"Caught expected TypeError: {e}")
except Exception as e:
    print(f"Caught unexpected error: {e}")

print("\nAttempting: df.drop(['Prediction'], axis=1)")
try:
    df.drop(['Prediction'], axis=1)
    print("Success: df.drop(['Prediction'], axis=1) worked")
except Exception as e:
    print(f"Caught unexpected error with axis=1: {e}")
