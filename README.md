# Lane Detection using OpenCV 🚗

This project is a simple yet effective **lane detection system** built with **Python** and **OpenCV**.  
It processes both images and videos to detect road lane markings using techniques like **Canny edge detection**, **region masking**, and the **Hough Line Transform**.

It was originally developed in **PyCharm** as a computer vision learning project and later extended to work on video streams.

---

## 🧩 What It Does

- Detects lane lines on roads from camera footage  
- Works on both **images** and **videos**  
- Uses **Canny Edge Detection** to find road edges  
- Focuses only on the **Region of Interest (ROI)** — where the road lies  
- Applies **Hough Transform** and line averaging to draw smooth lane lines  
- Displays the final result in real time

---

## 🧠 How It Works 

1. **Convert to Grayscale**  
   Reduces complexity by working with intensity instead of colors.

2. **Apply Gaussian Blur**  
   Removes noise and makes edge detection more stable.

3. **Detect Edges with Canny**  
   Highlights potential lane boundaries.

4. **Mask the ROI**  
   Keeps only the part of the image where lanes are expected.

5. **Detect Lines using Hough Transform**  
   Finds line segments that represent lane boundaries.

6. **Average the Lines**  
   Calculates a single smooth line for the left and right lanes.

7. **Overlay on the Original Frame**  
   Combines the result with the original video frame for visualization.

---

## 🧰 Tech Stack

- **Language:** Python 3  
- **Libraries:** OpenCV, NumPy, Matplotlib  
- **IDE:** PyCharm

---

## 🖥️ Demo

Here’s a sample video showing detected lane lines:

![Lane Detection Demo](output/resultVideo.gif)



---

## ⚙️ How to Run

### 1. Clone this repository
```bash
  git clone https://github.com/Rutviklahane17/Lane-Detection-OpenCV.git
  cd Lane-Detection-OpenCV
```   

### 2. (Optional) Create a virtual environment
```bash
   python -m venv venv
   
   # For Windows
   venv\Scripts\activate
   # For macOS/Linux
   source venv/bin/activate
```

### 3. Install dependencies
```bash
   pip install -r requirements.txt
```

### 4. Run the script
▶ For an image

Uncomment the image section in lane_detection.py and run:
```bash
  python lane_detection.py
```

▶ For a video

Uncomment the Video section or comment the image section in lane_detection.py , then run:
```bash
  python lane_detection.py
```

Press q to exit the video window when the program is running.

## 🏁 Results

- Smooth lane tracking even with slight curvature and camera shake

- Works efficiently on highway videos

- Easily tunable parameters for different lighting and road conditions


