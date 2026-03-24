# 🚀 TaskFlow Manager

## 📌 Project Overview

TaskFlow Manager is a Python-based task management system that uses core Data Structures like **Queue (FIFO)** and **Stack (LIFO)** to efficiently manage and process tasks.

---

## 🎯 Features

* 👤 Add and manage users
* 📋 Create tasks with title & description
* 🔗 Assign tasks to users
* 📥 Process tasks using Queue (First-In-First-Out)
* 📤 Track completed tasks using Stack (Last-In-First-Out)
* 📊 Display pending and completed tasks

---

## 🧠 Concepts Used

* Object-Oriented Programming (OOP)
* Queue (FIFO)
* Stack (LIFO)
* Modular Design (Models & Services)

---

## ⚙️ How It Works

1. Tasks are added → stored in Queue (Pending Tasks)
2. Tasks are completed → removed from Queue
3. Completed tasks → pushed into Stack (History)
4. Each task can be assigned to a user

---

## ▶️ How to Run

```bash
python main.py
```

---

## 📂 Project Structure

```
TaskFlow Manager/
│
├── Models/
│   ├── Task.py
│   ├── User.py
│   ├── Queue.py
│   ├── Stack.py
│   └── Graph.py
│
├── Service/
│   ├── task_service.py
│   └── user_service.py
│
└── main.py
```

---

## 💡 Example Output

```
1 - Learn OOPs - avish
2 - Learn DSA - avish
3 - Learn Artificial Intelligence - avish
4 - Learn Machine Learning - avish
```

---

## 🚀 Future Improvements

* Priority-based task scheduling (Heap)
* Task deadlines & reminders
* CLI menu system
* Task dependency using Graph

---

## 👨‍💻 Author

Avish

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
