# 📋 Changelog

All notable changes to this project will be documented here.

---

## [1.0.0] - 2024

### Added
- Real-time sign language detection using webcam
- LSTM neural network with 3 stacked layers
- MediaPipe Holistic integration for keypoint extraction (face, pose, both hands)
- Text-to-speech output using `pyttsx3`
- Probability visualization bars per sign
- Stability check — requires 10 consecutive consistent predictions before accepting a sign
- Confusion matrix and accuracy evaluation
- TensorBoard training logs
- Support for signs: `hello`, `thanks`, `iloveyou`, `cat`, `food`, `help`
- ESC key to quit, C key to clear sentence in detection window
- Fixed MediaPipe `>= 0.10` compatibility (removed deprecated module paths)
- Auto-stop camera after 20 seconds in test mode

---

## Upcoming

- [ ] Add more sign language gestures
- [ ] Export to a standalone Python `.py` script
- [ ] Add a simple GUI (Tkinter or Streamlit)
- [ ] Support for continuous sentence detection
- [ ] Model accuracy improvement with more training data
