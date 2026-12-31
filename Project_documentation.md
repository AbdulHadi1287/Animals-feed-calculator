# Project Documentation
## Farm Animal Feed Ration and Cost Calculator

---

## 1. Project Information

| Information | Details |
|---|---|
| Project Name | Farm Animal Feed Ration and Cost Calculator |
| Developer | Abdul Hadi |
| University | Superior University, Lahore |
| Course | Generative AI |
| Semester | First Semester |
| Programming Language | Python |
| Application Type | Windows Desktop Application |
| Database | SQLite |
| Development Environment | Visual Studio Code |

## 2. Introduction

The Farm Animal Feed Ration and Cost Calculator is a desktop application developed to simplify animal feed budgeting and expense estimation.

The application allows users to calculate daily, weekly and monthly feed quantities and associated costs through an interactive graphical user interface.

## 3. Problem Statement

Manual calculation of animal feed quantities and expenses can be time-consuming and prone to arithmetic errors.

Farmers need a simple solution to estimate feeding expenses, manage budgets and maintain previous calculation records.

This application addresses these challenges through automated calculations and local database storage.

## 4. Project Objectives

- Automate animal feed calculations.
- Estimate daily, weekly and monthly expenses.
- Reduce manual calculation errors.
- Provide a user-friendly graphical interface.
- Maintain calculation history.
- Support offline application usage.
- Provide Windows executable compatibility.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Tkinter | Graphical user interface |
| SQLite | Local database storage |
| Pathlib | File path management |
| Datetime | Date and time handling |
| PyInstaller | Executable generation |
| VS Code | Code development |
| GitHub | Version control and hosting |
| ChatGPT | AI-assisted development and debugging |

## 6. System Requirements

### Software Requirements

- Windows operating system
- Python 3.14 (tested version)
- Tkinter support
- SQLite support
- PyInstaller for executable generation

### Hardware Requirements

- Windows-compatible computer
- Available storage for application files
- Writable storage for calculation history
- Keyboard and mouse

## 7. System Architecture

The application consists of four main functional components.

### 7.1 Presentation Layer

Provides the graphical user interface through Tkinter.

### 7.2 Input Management

Collects animal information, feed quantities and feed prices.

### 7.3 Calculation Engine

Processes user inputs and calculates feed quantities and costs.

### 7.4 Database Management

Stores and retrieves calculation records using SQLite.

## 8. Application Workflow

1. Launch the application.
2. Select the animal type.
3. Enter the number of animals.
4. Enter daily feed per animal.
5. Enter feed price per kilogram.
6. Click Calculate.
7. Display daily, weekly and monthly results.
8. Save the calculation record.
9. Retrieve previous calculations through History.
10. Reset the form for another calculation.

## 9. Calculation Methodology

### Daily Feed

Daily Feed = Number of Animals × Feed per Animal

### Daily Cost

Daily Cost = Daily Feed × Price per Kilogram

### Weekly Feed

Weekly Feed = Daily Feed × 7

### Weekly Cost

Weekly Cost = Daily Cost × 7

### Monthly Feed

Monthly Feed = Daily Feed × 30

### Monthly Cost

Monthly Cost = Daily Cost × 30

## 10. Example Calculation

### Input Values

| Parameter | Value |
|---|---|
| Animal | Cow |
| Number of Animals | 20 |
| Daily Feed per Animal | 6 kg |
| Feed Price per kg | Rs. 60 |

### Calculated Results

| Duration | Feed Quantity | Total Cost |
|---|---:|---:|
| Daily | 120 kg | Rs. 7,200 |
| Weekly | 840 kg | Rs. 50,400 |
| Monthly | 3,600 kg | Rs. 216,000 |

## 11. Database Management

The application uses SQLite for permanent local storage of calculation history.

Database file:

`feed_calculator_history.db`

The calculation history interface displays:

- Date and Time
- Animal Type
- Number of Animals
- Daily Feed Quantity
- Daily Feeding Cost

The database is stored beside the executable when running the packaged application.

Personal database records are excluded from the public repository.

## 12. Installation and Execution

### Clone the Repository

```bash
git clone https://github.com/AbdulHadi1287/Animals-feed-calculator.git
```

### Open the Project Directory

```bash
cd Animals-feed-calculator
```

### Install Build Dependencies

```bash
py -m pip install -r requirements.txt
```

### Run the Application

```bash
py main.py
```

Alternatively, double-click `run_app.bat` on a Windows computer with the Python launcher installed.

## 13. Executable File Creation

The application was converted into a Windows executable using PyInstaller.

### Build Command

```bash
py -m PyInstaller --onefile --windowed --name "Farm Animal Feed Calculator" --icon "assets/farm_icon.ico" --add-data "assets;assets" main.py
```

### Build Options

| Option | Purpose |
|---|---|
| --onefile | Creates a single executable |
| --windowed | Hides the console window |
| --name | Specifies the application name |
| --icon | Assigns the custom application icon |
| --add-data | Includes application assets |

The generated executable is available in the local `dist` directory after building.

## 14. Testing and Results

The following functions were manually tested during development.

| Test Case | Expected Result | Status |
|---|---|---|
| Application Launch | Dashboard opens | Passed |
| Daily Feed Calculation | Correct quantity | Passed |
| Weekly Calculation | Correct weekly totals | Passed |
| Monthly Calculation | Correct monthly totals | Passed |
| Cost Calculation | Accurate estimated cost | Passed |
| Reset Function | Clears current inputs | Passed |
| Calculation History | Displays saved records | Passed |
| Database Persistence | Retains records after restart | Passed |
| Custom Icon | Displays application icon | Passed |
| EXE Execution | Runs outside VS Code | Passed |
| Desktop Shortcut | Opens application | Passed |

## 15. Challenges and Solutions

### Application Icon Error

A duplicate file extension caused an icon loading error.

**Solution:** Corrected the icon filename and verified its location.

### Database Storage

The packaged application required a persistent database location.

**Solution:** Configured the database path relative to the executable directory.

### Executable Generation

Application assets needed to be included during packaging.

**Solution:** Used the PyInstaller add-data option to include the assets folder.

## 16. Project Limitations

- Designed primarily for Windows.
- Uses user-provided feed quantities.
- Uses a fixed 30-day monthly calculation.
- Supports local database storage.
- Does not provide nutritional recommendations.

## 17. Future Enhancements

- PDF report generation
- Excel data export
- Multiple farm management
- Graphical expense analysis
- Custom calculation periods
- Feed price comparison
- Cloud database integration
- Mobile application development

## 18. Role of Generative AI

Generative AI was used throughout the development process for:

- Project planning
- Python programming assistance
- Graphical interface development
- Code explanation
- Error identification and debugging
- Application icon design
- Executable packaging guidance
- Technical documentation

The application was implemented and manually tested by the developer.

## 19. Learning Outcomes

This project helped me develop practical skills in Python programming, graphical user interface development, database integration, debugging, software packaging and GitHub repository management.

It also improved my understanding of how Generative AI can assist software development.

## 20. Conclusion

The Farm Animal Feed Ration and Cost Calculator demonstrates the practical application of Python in agricultural expense management.

The project combines automated calculations, local database storage and a graphical user interface to provide a simple desktop solution for feed budgeting.

---

## Developer

**Abdul Hadi**

BS Cyber Security  
Superior University, Lahore  
Generative AI — Semester Final Project

GitHub: [AbdulHadi1287](https://github.com/AbdulHadi1287)

---

**Smart Feeding. Better Planning.**
