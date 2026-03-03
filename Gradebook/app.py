
# import from Flask for the website 
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [

]

# homepage - passes students list
@app.route("/")
def home():
    return render_template("index.html", students=students) # without this, html wont have access to students list

# adding student names and grades
@app.route("/add", methods=["POST"])
def add():
    name = request.form.get('name')
    grades = request.form.get('grades')
    gradeList = [float(g.strip()) for g in grades.split(',')]
    average = sum(gradeList) / len(gradeList)
    average = round(average, 2)
    
    if average >= 90:
        letter = 'A'
    elif average >= 80:
        letter = 'B'
    elif average >= 70:
        letter = 'C'
    elif average >= 60:
        letter = 'D'
    else:
        letter = 'F'

    # append dictionary to students   hint: append = adds something to a list
    students.append(
    {'name': name, 'grades': gradeList, 'average': average, 'letter': letter}
    )

    # redirect back to homepage
    return redirect(url_for('home'))

@app.route("/delete/<int:index>")
def delete(index):
    students.pop(index) # removes students at position "index" from students list
    return redirect(url_for('home'))

if __name__=='__main__':    # without this, web app WILL NOT RUN
    app.run(debug=True)





    




