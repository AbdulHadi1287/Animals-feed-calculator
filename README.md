# 🌾 Farm Animal Feed Ration and Cost Calculator

A Python-based Windows desktop application designed to help farmers calculate animal feed requirements and estimate feeding expenses efficiently.

Developed as a semester final project for the Generative AI course at Superior University, Lahore.

---

## 📌 Project Overview

The Farm Animal Feed Ration and Cost Calculator simplifies feed budgeting by automatically calculating daily, weekly, and monthly feed quantities and costs based on user-provided information.

The application provides a graphical interface, local database storage, and calculation history.

## ✨ Key Features

- Animal selection
- Daily feed calculation
- Weekly feed calculation
- Monthly feed calculation
- Automatic cost estimation
- Calculation history
- SQLite database integration
- Reset functionality
- Custom application icon
- Windows executable support
- User-friendly graphical interface

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Tkinter | Graphical User Interface |
| SQLite | Database management |
| PyInstaller | Windows executable creation |
| VS Code | Development environment |
| GitHub | Project hosting and version control |
| ChatGPT | Development and debugging assistance |

## 📊 Example Calculation

### Input

| Parameter | Value |
|-----------|-------|
| Animal Type | Cow |
| Number of Animals | 20 |
| Daily Feed per Animal | 6 kg |
| Feed Price per kg | Rs. 60 |

### Output

| Duration | Total Feed | Total Cost |
|----------|------------|------------|
| Daily | 120 kg | Rs. 7,200 |
| Weekly | 840 kg | Rs. 50,400 |
| Monthly | 3,600 kg | Rs. 216,000 |

## 🧮 Calculation Logic

- Daily Feed = Number of Animals × Feed per Animal
- Daily Cost = Daily Feed × Price per kg
- Weekly Feed = Daily Feed × 7
- Weekly Cost = Daily Cost × 7
- Monthly Feed = Daily Feed × 30
- Monthly Cost = Daily Cost × 30

The calculator uses user-provided feed allowances for budgeting.

## 📂 Project Structure

```text
Animals-feed-calculator/
├── assets/
│   └── farm_icon.ico
├── main.py
└── README.md
```

## 🚀 How to Run

### Step 1: Clone the Repository

```bash
git clone https://github.com/AbdulHadi1287/Animals-feed-calculator.git
```

### Step 2: Open the Project

```bash
cd Animals-feed-calculator
```

### Step 3: Run the Application

Install Python with Tkinter support on Windows, then run:

```bash
py main.py
```

## 💾 Database Management

The application uses SQLite to store calculation history locally, allowing users to review previous feeding calculations.

## 💻 Windows Executable

The application has been successfully packaged into a Windows executable using PyInstaller and tested on Windows.

## 🎯 Future Improvements

- PDF report generation
- Excel export functionality
- Multiple farm management
- Feed price comparison
- Custom calculation periods
- Advanced graphical reports

## 👨‍💻 Developer

**Abdul Hadi**

- Program: BS Cyber Security
- University: Superior University, Lahore
- Course: Generative AI
- Semester: First Semester
- GitHub: [AbdulHadi1287](https://github.com/AbdulHadi1287)

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming
- GUI development
- Database integration
- Mathematical calculations
- Debugging and problem-solving
- Executable file creation
- GitHub project management
- AI-assisted software development

---

Developed by Abdul Hadi | Superior University

🌱 Smart Feeding. Better Planning.
