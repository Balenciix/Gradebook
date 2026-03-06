
# 📚 Gradebook

A full stack web application for tracking student grades, built with Python, Flask, HTML, and CSS.

---

## 🖥️ About The Project

Gradebook is a clean, minimal web app that allows teachers to manage grade records in one place. Users can add students with their grades, automatically calculate averages and letter grades, and delete records as needed.

This project was built as a personal learning project to practice full stack web development using Python and Flask.

---

## ✨ Features

- ➕ **Add Students** — Enter a student's name and comma-separated grades
- 🔢 **Auto Calculate** — Automatically computes the grade average and assigns a letter grade (A–F)
- 🎨 **Color Coded Grades** — Letter grades are color coded for quick readability
- 🗑️ **Delete Records** — Remove a student from the gradebook with one click
- ✅ **Form Validation** — Prevents empty submissions with HTML validation
- 📊 **Responsive Table** — Displays all student data in a clean, modern table

---

## 🛠️ Built With

- 🐍 **Python** — Core logic, grade calculations, letter grade assignment
- 🌐 **Flask** — Web framework, routing, form handling
- 🏗️ **HTML** — Structure and forms
- 🎨 **CSS** — Styling and layout
- 🔧 **Jinja2** — Templating engine to render dynamic data in HTML

---

## 🚀 Getting Started

### ⚙️ Requirements
- Python 3 installed
- Flask installed

### 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/gradebook.git
```

2. Navigate to the project folder:
```bash
cd gradebook
```

3. Install Flask:
```bash
pip3 install flask
```

4. Run the app:
```bash
python3 app.py
```

5. Open your browser and go to:
```
http://127.0.0.1:5000
```

---

## 📖 How It Works

1. Enter a student's name and their grades separated by commas (e.g. `90, 85, 78`)
2. Click **Add Student**
3. Flask receives the form data, calculates the average, and assigns a letter grade using Python logic
4. The student is added to the table and displayed using Jinja2
5. Click **Delete** to remove a student from the list

### 🔡 Letter Grade Scale
| Average | Letter Grade |
|---------|-------------|
| 90 – 100 | A |
| 80 – 89  | B |
| 70 – 79  | C |
| 60 – 69  | D |
| Below 60 | F |

---

# Demo
![CleanShot 2026-03-05 at 18 41 26](https://github.com/user-attachments/assets/d3946996-7306-421f-9e8f-69180d72edd4)






## 🧠 What I Learned

- 🌐 **Flask & Routing** — How to create routes with `@app.route()`, handle GET and POST requests, and use `redirect()` and `url_for()` to navigate between pages
- 📝 **HTML Forms** — How to build forms that send data to a backend using `action` and `method` attributes, and how to use the `required` attribute for validation
- 🎨 **CSS Styling** — How to style a modern, minimal UI using flexbox, box shadows, border radius, and color theming
- 🐍 **Python Logic** — How to process user input, split strings, convert data types, calculate averages, and use if/elif/else to assign letter grades
- 🔧 **Jinja2 Templating** — This was my first time learning Jinja2. I learned how Flask passes Python data into HTML templates using `render_template()`, how to loop through data with `{% for %}` blocks, and how to display dynamic values using `{{ }}` expressions. Using Jinja2 allowed me to build a fully dynamic table that updates in real time as students are added or removed

---
