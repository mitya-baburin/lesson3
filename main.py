from flask import Flask, render_template, request

app = Flask(__name__)

entries = {} # пустой словарь для записей

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/diary', methods=['GET', 'POST'])
def diary():
    global entries
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        entries[title] = content
    return render_template('notes.html', entries=entries)

if __name__ == '__main__':
    app.run(debug=True)