"""
Fix for corrupted Keras/TensorFlow cache
This will clear the corrupted ImageNet weights
"""

import os
import shutil

print("🔧 Fixing corrupted Keras cache...\n")

# Find Keras cache directory
keras_cache = os.path.expanduser("~/.keras")

if os.path.exists(keras_cache):
    print(f"📁 Found Keras cache at: {keras_cache}\n")
    
    # List what's in there
    models_dir = os.path.join(keras_cache, "models")
    if os.path.exists(models_dir):
        print("📦 Cached model files:")
        for file in os.listdir(models_dir):
            filepath = os.path.join(models_dir, file)
            size = os.path.getsize(filepath) / (1024*1024)
            print(f"   • {file} ({size:.2f} MB)")
        
        print("\n🗑️  Deleting corrupted cache...")
        shutil.rmtree(models_dir)
        os.makedirs(models_dir)
        print("✅ Cache cleared!")
    else:
        print("ℹ️  No models cache found")
else:
    print("ℹ️  No Keras cache directory found")

print("\n" + "="*70)
print("✅ FIX COMPLETE")
print("="*70)
print("\n📝 Next steps:")
print("   1. Run this script: python fix_keras_cache.py")
print("   2. Retrain model using the notebook")
print("   3. The ImageNet weights will download fresh")
print("="*70 + "\n")
