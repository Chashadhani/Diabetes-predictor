import pickle
import sys

print(f"Python version: {sys.version}")

# Try different methods to load the pickle file
methods = [
    ("Standard pickle.load", lambda f: pickle.load(f)),
    ("Latin1 encoding", lambda f: pickle.load(f, encoding='latin1')),
    ("Bytes encoding", lambda f: pickle.load(f, encoding='bytes')),
    ("ASCII encoding", lambda f: pickle.load(f, encoding='ASCII')),
]

for method_name, loader in methods:
    print(f"\n{'='*50}")
    print(f"Trying: {method_name}")
    print('='*50)
    try:
        with open('PKL File/final_model.pkl', 'rb') as file:
            model = loader(file)
        print(f"✅ SUCCESS!")
        print(f"Model type: {type(model)}")
        print(f"Model class: {model.__class__.__name__}")
        
        # Check if it has predict method
        if hasattr(model, 'predict'):
            print("✅ Model has predict() method")
            
            # Try a test prediction
            import numpy as np
            test_data = np.array([[1, 85, 66, 29, 0, 26.6, 0.351, 31]])
            prediction = model.predict(test_data)
            print(f"✅ Test prediction successful: {prediction}")
            
            if hasattr(model, 'predict_proba'):
                print("✅ Model has predict_proba() method")
            else:
                print("⚠️  Model does NOT have predict_proba() method")
        
        print(f"\n🎉 Use this encoding: {method_name}")
        break
        
    except Exception as e:
        print(f"❌ Failed: {e}")

print("\n" + "="*50)
