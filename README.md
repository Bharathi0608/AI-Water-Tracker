
# 💧 AI Water Tracker

An AI-powered hydration tracking application built with Python, Streamlit, SQLite, and Generative AI.

Track your daily water intake, monitor hydration progress, receive AI-generated health feedback, and visualize your hydration history through an interactive dashboard.

---

## 🚀 Features

### 📊 Interactive Dashboard
- Real-time water intake tracking
- Daily hydration progress calculation
- Goal-based progress monitoring
- Clean and modern UI

### 🤖 AI Hydration Assistant
- Personalized hydration analysis
- Daily water intake recommendations
- Health tips based on consumption
- AI-generated feedback using LLMs

### 📈 Water Intake Analytics
- Historical water intake records
- Interactive charts and visualizations
- Progress tracking toward daily goals
- Data persistence using SQLite

### 🗄 Database Integration
- SQLite database storage
- Automatic logging of intake records
- Historical data retrieval
- User-specific hydration records

### 🌐 API Support
- FastAPI backend integration
- Hydration history endpoints
- RESTful API architecture

---

## 🛠 Tech Stack

### Frontend
- Streamlit

### Backend
- Python
- FastAPI

### Database
- SQLite

### AI
- Groq API / Gemini API
- LangChain

### Data Processing
- Pandas

---

## 📂 Project Structure

```bash
AI-Water-Tracker/
│
├── src/
│   ├── agent.py
│   ├── api.py
│   ├── dashboard.py
│   ├── database.py
│   └── logger.py
│
├── water_tracker.db
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/Bharathi0608/AI-Water-Tracker.git
cd AI-Water-Tracker
```

### 2️⃣ Create Virtual Environment

```bash
conda create -n water-tracker python=3.10
conda activate water-tracker
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

### For Groq

```env
GROQ_API_KEY=your_groq_api_key
```

### For Gemini

```env
GOOGLE_API_KEY=your_google_api_key
```

---

## ▶️ Run Dashboard

```bash
streamlit run src/dashboard.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

## ▶️ Run FastAPI Backend

```bash
uvicorn src.api:app --reload
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 📸 Application Screens

### 🏠 Home Page
![Home Page](assets/homepage.jpeg)
- Welcome screen
- Project overview
- Quick navigation

### 📊 Dashboard
![Dashboard](assets/dashboard.jpeg)
- Current intake tracking
- Goal monitoring
- Progress percentage
- AI hydration analysis

### 📚 History Page
![History Page](assets/history.jpeg)
- Water intake records
- Historical data visualization
- User-specific tracking

---

## 📈 Example Workflow

1. Enter User ID
2. Enter Water Intake (ml)
3. Click Submit
4. Data gets stored in SQLite
5. AI analyzes hydration status
6. Dashboard updates progress
7. History records are maintained

---

## 🔮 Future Improvements

- User Authentication
- Weekly Analytics
- Monthly Reports
- Email Notifications
- Hydration Reminders
- Mobile Responsive UI
- Cloud Database Integration
- Deployment on Streamlit Cloud

---

## 👨‍💻 Author

**Bharathi S**

GitHub:
https://github.com/Bharathi0608

---

## ⭐ Support

If you found this project useful, consider giving it a star on GitHub.

⭐ Star the repository
🍴 Fork the project
🛠 Contribute improvements

---

## 📄 License

This project is licensed under the MIT License.