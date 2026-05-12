# 🤟 Real-Time Sign Language Detection

A deep learning project that detects and recognizes sign language gestures in **real time** using a webcam. It uses **MediaPipe Holistic** for keypoint extraction and an **LSTM neural network** to classify sign language actions — with optional **text-to-speech** output.

---

## 📽️ Demo

> The model detects signs like `hello`, `thanks`, `iloveyou`, `cat`, `food`, `help` and displays them live on screen with probability bars.

---

## 🧠 How It Works

1. **Webcam feed** is captured using OpenCV.
2. **MediaPipe Holistic** extracts 1662 keypoints per frame (face, pose, left hand, right hand).
3. A **30-frame sliding window** of keypoints is passed to the model.
4. An **LSTM neural network** classifies the sequence into a sign.
5. Detected signs are displayed on screen and optionally **spoken aloud** via `pyttsx3`.

---

## 🗂️ Project Structure

```
RealTimeSignLanguageDetection/
│
├── RealTimeSignLanguageDetection.ipynb   # Main Jupyter Notebook
├── model.h5                              # Trained Keras model (generated after training)
├── model_weights.h5                      # Saved model weights (generated after training)
├── MP_Data/                              # Keypoint data collected for training
│   ├── hello/
│   ├── thanks/
│   └── iloveyou/
└── Logs/                                 # TensorBoard training logs
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Dishant2436/RealTimeSignLanguageDetection.git
cd RealTimeSignLanguageDetection
```

### 2. Install Dependencies

```bash
pip install tensorflow opencv-python mediapipe scikit-learn matplotlib pyttsx3 visualkeras
```

> **Python 3.8–3.10** is recommended for full TensorFlow + MediaPipe compatibility.

---

## 🚀 Usage

Open the notebook and run the cells **in order**:

```bash
jupyter notebook RealTimeSignLanguageDetection.ipynb
```

### Steps inside the notebook:

| Step | Description |
|------|-------------|
| 1 | Install & import dependencies |
| 2 | Set up MediaPipe Holistic for keypoint detection |
| 3 | Extract keypoints from face, pose, and hands |
| 4 | Create data folders for each sign |
| 5 | Collect 30 video sequences per sign (30 frames each) |
| 6 | Preprocess data and create labels/features |
| 7 | Build and train the LSTM model |
| 8 | Make predictions on test data |
| 9 | Save model weights |
| 10 | Evaluate with confusion matrix & accuracy score |
| 11 | Run real-time detection via webcam |

---

## 🏗️ Model Architecture

```
LSTM(64)  →  LSTM(128)  →  LSTM(64)  →  Dense(64)  →  Dense(32)  →  Dense(num_actions, softmax)
```

- **Input shape:** `(30 frames, 1662 keypoints)`
- **Optimizer:** Adam
- **Loss:** Categorical Crossentropy
- **Epochs:** 2000

---

## 🎯 Supported Signs

| Sign | Label |
|------|-------|
| Hello | `hello` |
| Thank You | `thanks` |
| I Love You | `iloveyou` |
| Cat | `cat` |
| Food | `food` |
| Help | `help` |

> You can add your own signs by modifying the `actions` array and collecting new training data.

---

## 🖥️ Real-Time Detection Controls

| Key | Action |
|-----|--------|
| `ESC` | Quit the detection window |
| `C` | Clear the current sentence |

---

## 📊 Evaluation

- Evaluated using **Multilabel Confusion Matrix** and **Accuracy Score** from `scikit-learn`.
- Training logs viewable with TensorBoard:

```bash
tensorboard --logdir=Logs
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| TensorFlow / Keras | LSTM model training & inference |
| MediaPipe | Real-time keypoint extraction |
| OpenCV | Webcam capture & display |
| scikit-learn | Data splitting & evaluation |
| pyttsx3 | Text-to-speech output |
| Matplotlib | Visualization |

---

## 📌 Notes

- Make sure your **webcam** is connected and accessible before running the detection cell.
- The `model.h5` file is generated after training — you must train the model before running real-time detection.
- MediaPipe `>= 0.10` removed certain module paths; the notebook handles this with updated imports.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Dishant Kumar**
- 📧 Email: [dishantsharma126@gmail.com](mailto:dishantsharma126@gmail.com)
- 🐙 GitHub: [@Dishant2436](https://github.com/Dishant2436)

---

## 🙌 Acknowledgements

- [MediaPipe by Google](https://mediapipe.dev/)
- [TensorFlow / Keras](https://www.tensorflow.org/)
- Inspired by Nicholas Renotte's action detection tutorial
