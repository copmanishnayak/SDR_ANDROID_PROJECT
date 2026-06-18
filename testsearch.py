from search_engine import search_mobile
import os

db_folder = r"G:\my\DB"

print("Folder Exists :", os.path.exists(db_folder))

print("Files :")
for f in os.listdir(db_folder):
    if f.endswith(".db"):
        print(f)

result = search_mobile(
    db_folder,
    "9024315012"
)

print("\nRESULT =")
print(result)