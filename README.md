# Real-Time Face Recognition System 👤📷

A Python-based application that detects and identifies faces in real-time using your webcam. The system compares live video feed against a local folder of known faces (`fotograflar/`) and labels them accordingly.

## 🚀 Features
* **Real-time Detection:** Detects faces instantly using the webcam.
* **Custom Identity:** Learns from a local folder; just drop photos in, and it learns the names.
* **Privacy Focused:** All data is processed locally. No cloud upload.
* **Robust Matching:** Uses `dlib`'s state-of-the-art face recognition models.
* **Smart Handling:** Includes safeguards for Windows camera compatibility and memory alignment issues.

## 🛠️ Technologies Used
This project was built using the following open-source libraries:
* **Python 3.10**
* **OpenCV** (Computer Vision & Image Processing)
* **face_recognition** (Dlib wrapper for easy face encoding)
* **NumPy** (Matrix operations)

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Ettatar/folder-based-face-recognition.git](https://github.com/Ettatar/folder-based-face-recognition.git)
   cd folder-based-face-recognition
Install Dependencies

Bash

pip install opencv-python face_recognition numpy
(Note: Ensure you have dlib installed correctly for your OS)

Prepare Photos

Create a folder named fotograflar in the main directory.

Add photos of the people you want to recognize.

Name the files as the person's name (e.g., Ali.jpg, Ayse.png).

▶️ Usage
Run the main script:

Bash

python main.py
Press 'q' to quit the application.

⚠️ Privacy Note
Due to privacy reasons, the fotograflar (photos) folder is not included in this repository. You must create your own folder and add your own images to make the system work.

🤝 Acknowledgements
This project was developed as a learning initiative to understand Computer Vision concepts, handling version conflicts (Numpy/OpenCV), and building real-time AI applications.