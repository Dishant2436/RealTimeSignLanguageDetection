# 📂 Data Directory

This folder contains the collected keypoint data used for training.

## Structure

```
data/
└── MP_Data/
    ├── hello/
    │   ├── 0/   ← 30 .npy files (one per frame)
    │   ├── 1/
    │   └── ...  ← 30 sequences total
    ├── thanks/
    └── iloveyou/
```

## How to Collect Data

Run the **"Setup Folders for Collection"** and **"Collect Keypoint Values"** cells
in the notebook. Each sign needs **30 sequences × 30 frames** of keypoint data.

> ⚠️ This folder is excluded from GitHub via `.gitignore` due to large file sizes.
> Collect your own data by running the notebook from scratch.
