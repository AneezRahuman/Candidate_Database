# Candidate Database Management System

A simple Python-based candidate database management system designed to store, manage, and retrieve candidate information efficiently using JSON-based data persistence.

The application provides a command-line interface that allows users to add new candidates, view existing records, and search for candidates by name.

## 🚀 Features

- **Add Candidates:** Register new candidates with their personal, educational, professional, and skill-related information.
- **View Candidates:** Display all candidate records stored in the database.
- **Search Candidates:** Search for a specific candidate using their name.
- **JSON Data Storage:** Store candidate information in a structured JSON file.
- **Data Persistence:** Automatically save candidate records so that information remains available after restarting the application.
- **Input Validation:** Handle invalid numerical inputs to prevent basic data-entry errors.
- **Case-Insensitive Search:** Search for candidates without worrying about uppercase or lowercase letters.

## 🛠️ Technologies Used

- Python 3
- JSON
- File Handling
- Lists and Dictionaries
- Functions
- Exception Handling

## 📂 Project Structure

```text
Candidate_Database/
│
├── main.py             # Main application logic
├── candidates.json     # Candidate database (generated when data is saved)
└── README.md           # Project documentation
```

## 📋 Candidate Information

Each candidate record contains the following information:

| Field | Description |
|---|---|
| Name | Candidate's name |
| Age | Candidate's age |
| Degree | Educational qualification |
| Experience | Years of professional experience |
| Skills | Technical and professional skills |
| Expected Salary | Candidate's expected salary |

## ⚙️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/AneezRahuman/Candidate_Database.git
```

### 2. Navigate to the Project Directory

```bash
cd Candidate_Database
```

### 3. Run the Application

Make sure Python 3 is installed.

```bash
python main.py
```

No external Python packages are required.

## 💻 Application Menu

After running the program, the following interactive menu will appear:

```text
===== CANDIDATE DATABASE =====

1. Add new candidate
2. Display candidates
3. Search candidates
4. Exit

Enter your choice:
```

Choose an option to manage candidate records.

## 💾 Data Storage

The application uses Python's built-in JSON module to manage candidate data.

- Candidate information is stored in `candidates.json`.
- New candidate records are automatically saved.
- Existing records are loaded when the application starts.
- The JSON format makes candidate data easy to read and process.

## 🎯 Learning Objectives

This project demonstrates practical applications of fundamental Python programming concepts:

- Creating and managing structured databases using lists and dictionaries.
- Reading and writing JSON files.
- Implementing basic CRUD-related operations.
- Handling user input and exceptions.
- Building reusable functions.
- Implementing search functionality.
- Understanding data persistence in Python applications.

## 🔮 Future Improvements

Potential enhancements to make the system more comprehensive:

- Update and delete candidate records.
- Search candidates using skills and educational qualifications.
- Implement advanced filtering based on experience and expected salary.
- Introduce unique candidate IDs.
- Integrate SQLite or PostgreSQL for database management.
- Develop a web-based candidate management dashboard.
- Integrate AI-powered resume parsing and candidate matching.

## 👨‍💻 Author

**Aneez Rahuman M**

GitHub: [@AneezRahuman](https://github.com/AneezRahuman)

---

⭐ If you find this project interesting, consider giving the repository a star!
