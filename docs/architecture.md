# 🏗️ Model Architecture

## LSTM Neural Network

```
Input (30 frames × 1662 keypoints)
        ↓
LSTM(64, return_sequences=True, activation='relu')
        ↓
LSTM(128, return_sequences=True, activation='relu')
        ↓
LSTM(64, return_sequences=False, activation='relu')
        ↓
Dense(64, activation='relu')
        ↓
Dense(32, activation='relu')
        ↓
Dense(num_actions, activation='softmax')
        ↓
Output (Sign Label + Confidence Score)
```

## Keypoint Extraction (1662 features per frame)

| Body Part   | Landmarks | Features each | Total  |
|-------------|-----------|---------------|--------|
| Pose        | 33        | x, y, z, vis  | 132    |
| Face        | 468       | x, y, z       | 1404   |
| Left Hand   | 21        | x, y, z       | 63     |
| Right Hand  | 21        | x, y, z       | 63     |
| **Total**   |           |               | **1662** |

## Training Config

- **Optimizer:** Adam
- **Loss:** Categorical Crossentropy
- **Epochs:** 2000
- **Sequence Length:** 30 frames
- **Train/Test Split:** 95% / 5%
