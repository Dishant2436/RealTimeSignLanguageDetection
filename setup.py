from setuptools import setup, find_packages

setup(
    name="RealTimeSignLanguageDetection",
    version="1.0.0",
    description="Real-time sign language detection using LSTM and MediaPipe Holistic",
    author="Dishant Kumar",
    author_email="dishantsharma126@gmail.com",
    url="https://github.com/Dishant2436/RealTimeSignLanguageDetection",
    license="MIT",
    python_requires=">=3.8",
    install_requires=[
        "tensorflow>=2.10.0",
        "opencv-python>=4.7.0",
        "mediapipe>=0.10.0",
        "scikit-learn>=1.2.0",
        "matplotlib>=3.6.0",
        "numpy>=1.23.0",
        "pyttsx3>=2.90",
        "visualkeras>=0.0.2",
        "scipy>=1.10.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Multimedia :: Video",
    ],
)
