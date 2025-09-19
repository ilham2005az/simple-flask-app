from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    user_input = request.form['text']
    return render_template('result.html', output=user_input)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')