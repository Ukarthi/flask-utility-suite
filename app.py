from flask import Flask
app = Flask(__name__)
@app.route('/welcome')
def welcome():
    return f"<center><big> welcome to Flaskapp </big></center>"

if __name__ == '__main__':
    app.run(debug=True)
