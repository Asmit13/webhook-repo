# Webhook Receiver (Flask)

A simple and lightweight webhook receiver built using Flask.  
This project is designed to accept and handle incoming `POST` requests from webhook providers like GitHub, Stripe, or any external service.

It is useful for learning how webhooks work, testing integrations, and building event-driven systems.

---

## 🚀 Features

- Receives webhook `POST` requests
- Parses JSON payloads
- Returns proper HTTP responses
- Easy to extend for custom logic
- Minimal and clean Flask setup

---

## 🛠 Tech Stack

- Python 3.8+
- Flask
- REST API

---

## 📂 Project Structure

```
webhook-repo/
│
├── app/                # Main application logic
├── static/             # Static files (if any)
├── templates/          # HTML templates (if used)
├── run.py              # Application entry point
├── requirements.txt    # Project dependencies
└── README.md
```

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Asmit13/webhook-repo.git
cd webhook-repo
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
```

### 3️⃣ Activate the virtual environment

**Mac/Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Server

```bash
python run.py
```

The server will start at:

```
http://127.0.0.1:5000/
```

If your webhook endpoint is configured as:

```
/webhook/receiver
```

Then full URL will be:

```
http://127.0.0.1:5000/webhook/receiver
```

---

## 🧪 Testing the Webhook

You can test using curl:

```bash
curl -X POST http://127.0.0.1:5000/webhook/receiver \
     -H "Content-Type: application/json" \
     -d '{"event": "test_event", "status": "success"}'
```

If everything is working correctly, you should receive a success response and see the payload logged in the console.

---

## 🔐 Notes on Webhooks

- Always validate webhook signatures in production.
- Return proper HTTP status codes (`200 OK` for success).
- Avoid exposing your local server directly — use tools like ngrok for public testing.

---

## 📈 Future Improvements

- Add signature verification
- Add logging system
- Store webhook payloads in database
- Add Docker support

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repo
2. Create a new branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is open-source and available for learning and development purposes.

---

## 👨‍💻 Author

Asmit Aditya Singh  
GitHub: https://github.com/Asmit13
