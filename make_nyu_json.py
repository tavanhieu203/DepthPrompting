import os
import json

DATA_ROOT = r"D:\data\nyudepthv2"

train_list = []
val_list = []

# TRAIN
train_dir = os.path.join(DATA_ROOT, "train")
for scene in os.listdir(train_dir):
    scene_dir = os.path.join(train_dir, scene)
    if not os.path.isdir(scene_dir):
        continue
    for f in os.listdir(scene_dir):
        if f.endswith(".h5"):
            train_list.append({
                "filename": f"train/{scene}/{f}"
            })

# VAL (official)
val_dir = os.path.join(DATA_ROOT, "val", "official")
for f in os.listdir(val_dir):
    if f.endswith(".h5"):
        val_list.append({
            "filename": f"val/official/{f}"
        })

split = {
    "train": train_list,
    "val": val_list,
    "test": val_list   # test dùng official val
}

os.makedirs("data/data_split", exist_ok=True)

with open("data/data_split/nyu.json", "w") as f:
    json.dump(split, f, indent=2)

print("Saved data/data_split/nyu.json")
print(f"Train samples: {len(train_list)}")
print(f"Val/Test samples: {len(val_list)}")
