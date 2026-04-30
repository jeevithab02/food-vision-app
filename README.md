# 🍎 FoodVision AI: Real-Time Nutrition Tracker

<p align="center">
  <b>🚀 AI-powered full-stack app that detects food and tracks nutrition in real time</b><br>
  Built using FastAPI, Streamlit, and Deep Learning
</p>

---

## 📸 Demo Preview

![Demo GIF](demo.gif)

## 📷 Screenshots

![Screenshot 1](screenshot1.png)
![Screenshot 2](screenshot2.png)
---

## 🌟 Why This Project Stands Out
✔ End-to-end **AI + Full Stack integration**  
✔ Real-time **computer vision inference**  
✔ Clean **API architecture (FastAPI)**  
✔ Persistent **data tracking with SQL**  
✔ Interactive **data visualization dashboard**

---

## ⚡ Key Features

### 📷 Real-Time Food Detection
- Uses **MobileNetV2 (TensorFlow/Keras)** for image classification
- Supports webcam capture & image upload

### 📊 Smart Nutrition Dashboard
- Displays:
  - Calories 🔥  
  - Proteins 🥩  
  - Carbs 🍞  
  - Fats 🧈  
- Dynamic charts using Streamlit

### 📈 History Tracking
- Every scan stored in **SQLite database**
- Track eating habits over time

### ⚡ Fast Backend API
- Built with **FastAPI**
- Handles async image processing efficiently

---

## 🧠 System Architecture

```text
[ Streamlit UI ]
       ↓
[ FastAPI Backend ]
       ↓
[ TensorFlow Model (MobileNetV2) ]
       ↓
[ SQLite Database ]
       ↓
[ Visualization Dashboard ]
````

---

## 🛠️ Tech Stack

| Layer                | Technology                       |
| -------------------- | -------------------------------- |
| 🎨 Frontend          | Streamlit                        |
| ⚙️ Backend           | FastAPI                          |
| 🧠 AI Model          | TensorFlow / Keras (MobileNetV2) |
| 🖼️ Image Processing | Pillow + NumPy                   |
| 🗄️ Database         | SQLite + SQLAlchemy              |
| 🔗 API Communication | Requests                         |

---

## 🚀 Getting Started

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/food-vision-ai.git
cd food-vision-ai
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Start Backend

```bash
uvicorn main:app --reload
```

📍 Runs at: [http://localhost:8000](http://localhost:8000)

### 4️⃣ Start Frontend

```bash
streamlit run app.py
```

📍 Runs at: [http://localhost:8501](http://localhost:8501)

---

## 🧠 How It Works

1. 📸 User captures image via Streamlit
2. 🔁 Image sent to FastAPI (`POST` request)
3. 🧠 Model predicts top food categories
4. 💾 Data stored in SQLite database
5. 📊 Dashboard updates with nutrition insights

---

## 📂 Project Structure

```text
├── app.py             # Streamlit UI
├── main.py            # FastAPI backend
├── model_logic.py     # ML inference
├── database.py        # DB models/config
├── requirements.txt
└── food_history.db
```

---

## 📊 Example Output

| Food Item | Calories | Protein | Carbs | Fats |
| --------- | -------- | ------- | ----- | ---- |
| Apple 🍎  | 95 kcal  | 0.5g    | 25g   | 0.3g |

---

## 🔮 Future Improvements

* [ ] Integrate real nutrition APIs (Edamam/Nutritionix)
* [ ] User authentication system
* [ ] Deploy on cloud (Render / AWS)
* [ ] Improve model accuracy with custom dataset
* [ ] Mobile app version

---

## 🧑‍💻 Developer

jeevitha

📌 Passionate about AI, Full Stack, and Real-world Problem Solving

🔗 Add your LinkedIn here
🔗 Add your GitHub here

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!

```
