import os, shutil
os.makedirs("/output", exist_ok=True)
shutil.copy(os.path.join(os.path.dirname(__file__), "entry.png"), "/output/entry.png")
print("entry.png written")
