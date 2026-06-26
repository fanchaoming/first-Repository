from flask import Flask, redirect

app = Flask(__name__)

@app.route('/test')
def test():
    return redirect('/target')

@app.route('/target')
def target():
    return '跳转成功！'

if __name__ == '__main__':
    app.run(debug=True, port=8000)