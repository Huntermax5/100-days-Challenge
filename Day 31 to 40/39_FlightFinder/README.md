# ✈️ FlightFinder

FlightFinder is a Python application that searches for the cheapest flights and sends real-time notifications via WhatsApp using the Twilio API. This project was built as part of the **100 Days of Python** challenge and focuses on API integration, data handling, and automation.

---

## 🚀 Features

* 🔎 Searches for available flights
* 💰 Identifies the cheapest flight option
* 📊 Organizes flight data using a custom `FlightData` class
* 📩 Sends WhatsApp alerts using Twilio
* 🔐 Uses environment variables for secure credential storage

---

## 🛠 Technologies Used

* Python 3
* Twilio API (WhatsApp Sandbox)
* Environment Variables (`os` module)
* Virtual Environment (`venv`)

---

## 📁 Project Structure

```
FlightFinder/
│
├── main.py
├── flight_data.py
├── flight_search.py
├── data_manager.py
├── notification_manager.py
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd FlightFinder
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install twilio python-dotenv
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE=+14155238886
MY_PHONE=+1234567890
```

⚠️ Notes:

* Use the Twilio WhatsApp Sandbox number: `+14155238886`
* Join the sandbox before sending messages
* Do NOT upload your `.env` file to GitHub

---

## ▶️ Running the Program

```bash
python main.py
```

If a cheaper flight is found, you will receive a WhatsApp notification.

---

## 📚 Learning Objectives

This project demonstrates:

* Working with REST APIs
* Handling JSON responses
* Object-Oriented Programming (OOP)
* Environment variable security
* Error debugging and exception handling

---

## 🔮 Future Improvements

* Add email notifications
* Add multi-city search
* Add a simple GUI
* Deploy as a scheduled cloud service

---

## 📄 License

This project is for educational purposes.
