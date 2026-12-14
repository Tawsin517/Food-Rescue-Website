# 🍃 Food Rescue – Food Waste Reduction Website

A Python Flask-based web application designed to reduce food waste by connecting people who have surplus food with those who need it.

## 📌 Project Overview

Food waste is a major problem in our society, while many people struggle to access sufficient food. **Food Rescue** aims to help address this issue by providing a simple online platform where food donors can share surplus food and receivers can find and claim available food.

The platform includes three types of users: Donors, Receivers, and Administrators.

## 🎯 Project Objectives

- Reduce food waste by encouraging food sharing.
- Connect food donors with people who need food.
- Make surplus food information easily accessible.
- Help receivers find available food based on name, category, and location.
- Provide a simple and organized food-sharing system.

## ✨ Key Features

### 👤 User Authentication
- User registration and login.
- Separate roles for Donors and Receivers.
- Password hashing for better security.
- Logout functionality.

### 🍱 Donor Features
- Add surplus food listings.
- Provide food name, category, quantity, location, and expiry date.
- View personal food listings.
- Delete food listings.

### 🔍 Receiver Features
- Browse available food.
- Search food by name or category.
- Filter food by location.
- Claim available food.
- View claim history.
- Automatically update available food quantity after a claim.

### 🛠️ Admin Features
- Access the admin dashboard.
- View registered users.
- Monitor food listings and claims.
- View donor and receiver information.
- Monitor claimed food quantities.

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| HTML | Webpage structure |
| CSS | Website styling |
| JSON | Data storage |
| Werkzeug | Password hashing and security |
| UUID | Generating unique IDs |

## 📂 Project Structure

```text
Food_Rescue_Website/
│
├── app.py
│
├── data/
│   ├── users.json
│   ├── foods.json
│   └── claims.json
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── donor_dashboard.html
│   ├── receiver_dashboard.html
│   ├── admin_dashboard.html
│   └── 404.html
│
├── static/
│   └── css/
│       └── style.css
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project on your computer.

### 1. Clone the Repository

```bash
git clone https://github.com/Tawsin517/Food-Rescue-Website.git
```

### 2. Open the Project Folder

```bash
cd Food-Rescue-Website
```

### 3. Install Required Packages

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Your Browser

Visit:

```text
http://127.0.0.1:5000/
```

## 🔄 How It Works

1. A user registers as a Donor or Receiver.
2. Donors add details about their surplus food.
3. Receivers browse, search, and filter available food.
4. Receivers claim the food they need.
5. The available food quantity is automatically updated.
6. Administrators monitor users, listings, and claims.

## 💡 Benefits of the Project

- Helps reduce unnecessary food waste.
- Encourages food sharing and community support.
- Makes finding available food easier.
- Saves time through online food listings and search.
- Provides organized food and user records.

## 🚀 Future Improvements

- Add an option to edit existing food listings.
- Integrate a MySQL database.
- Add food images.
- Introduce email or SMS notifications.
- Add Google Maps integration.
- Implement food pickup and delivery tracking.
- Improve the admin dashboard.
- Deploy the website online.

## 👥 Project Type

**Academic Team Project**

Developed as a Python-based web development project using Flask.

## 📄 License

This project is developed for educational purposes.
