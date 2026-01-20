# AI Review Analyzer

AI Review Analyzer is a Flask-based web application that converts unstructured customer reviews (like those from Amazon or Flipkart) into structured insights such as sentiment, key themes, pros, cons, and reviewer name using OpenAI's language models.

This project demonstrates how to build a reliable LLM-powered application with proper validation and backend architecture.

---

## 🚀 Features

- Analyze real-world product reviews
- Extract:
  - Overall sentiment (positive / negative)
  - Key themes
  - Pros and cons
  - Reviewer name (if available)
- Uses OpenAI for accurate and structured outputs
- Pydantic-based schema validation to prevent invalid responses
- Simple and clean Flask web interface

---

## 🧠 Tech Stack

- **Python**
- **Flask** – backend web framework
- **OpenAI API** – language model
- **LangChain** – LLM abstraction
- **Pydantic** – structured output validation
- **HTML/CSS** – frontend

---

## 📂 Project Structure

```
ai-review-analyzer/
│
├── app.py                  # Flask app entry point
├── analyzer.py             # LLM interaction logic
├── schema.py               # Pydantic data model
├── requirements.txt        # Project dependencies
├── .gitignore
├── .env                    # Environment variables (not committed)
│
├── templates/
│   └── index.html          # Frontend UI
│
└── README.md
```

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/<your-username>/ai-review-analyzer.git
cd ai-review-analyzer
```

### 2️⃣ (Optional but recommended) Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Set up environment variables

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your_openai_api_key_here
```

⚠️ **Do not commit this file to GitHub**

### 5️⃣ Run the application

```bash
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🧪 Example Input

```
Using this phone for 2 weeks now. Performance is very fast and camera is good.
Battery lasts a full day. However, phone feels heavy and price is high.
Pros:
- Fast performance
- Good camera
Cons:
- Heavy
- Expensive
Review by Rohit
```

### ✅ Example Output

```
Sentiment: Positive
Key Themes: Performance, Camera, Battery, Price
Pros: Fast performance, Good camera
Cons: Heavy, Expensive
Reviewer: Rohit
```

---

## 🧩 Key Learning Outcomes

- How to build a production-style LLM application
- Handling unreliable LLM outputs using structured schemas
- Safe API key management with environment variables
- Clean backend architecture for AI-powered apps

---

## 📌 Why OpenAI Instead of Free Models?

Free inference APIs (e.g., Hugging Face) can be unreliable for structured output.

OpenAI provides:
- Better instruction following
- Reliable structured responses
- Lower debugging overhead

This makes the project more robust and interview-ready.

---

## 🚀 Future Improvements

- Bulk review analysis
- Support for neutral sentiment
- User authentication
- Deployment on cloud platforms (Render / Railway)
- UI improvements

---

## 📄 License

This project is for educational and learning purposes.

---

## ✅ What to do now

1. Save this as **`README.md`**
2. Commit and push:

```bash
git add README.md
git commit -m "Add project README"
git push
```

---

