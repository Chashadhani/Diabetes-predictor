import joblib
import numpy as np

# Load the model
model = joblib.load('PKL File/final_model.pkl')

print("="*60)
print("MODEL INFORMATION")
print("="*60)
print(f"Model type: {type(model)}")
print(f"Model class: {model.__class__.__name__}")

# If it's a pipeline, inspect the steps
if hasattr(model, 'steps'):
    print(f"\n📋 Pipeline Steps:")
    for i, (name, step) in enumerate(model.steps):
        print(f"  {i+1}. {name}: {type(step).__name__}")
    
    # Get the first step (usually the preprocessor)
    first_step = model.steps[0][1]
    print(f"\n🔍 First step type: {type(first_step).__name__}")
    
    # If it's a ColumnTransformer, check what it needs
    if hasattr(first_step, 'transformers_'):
        print(f"\n📊 ColumnTransformer Details:")
        for name, transformer, columns in first_step.transformers_:
            print(f"  - {name}: {type(transformer).__name__}")
            print(f"    Columns: {columns}")
    
    # Check n_features_in_
    if hasattr(first_step, 'n_features_in_'):
        print(f"\n🔢 Expected number of input features: {first_step.n_features_in_}")
    
    # Check feature_names_in_
    if hasattr(first_step, 'feature_names_in_'):
        print(f"\n📝 Expected feature names:")
        for i, name in enumerate(first_step.feature_names_in_):
            print(f"  {i+1}. {name}")

print("\n" + "="*60)
