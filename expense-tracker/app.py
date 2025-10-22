from flask import Flask, render_template, request, redirect
import database

app = Flask(__name__)

@app.route('/')
def index():
    expenses = database.get_expenses()
    total = sum([e[2] for e in expenses])
    return render_template('index.html', expenses=expenses, total=total)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        amount = float(request.form['amount'])
        category = request.form['category']
        database.add_expense(name, amount, category)
        return redirect('/')
    return render_template('add_expense.html')

if __name__ == '__main__':
    database.create_table()
    app.run(debug=True)
