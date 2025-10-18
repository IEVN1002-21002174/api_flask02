from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
   return "hello world!" 

@app.route('/hola')
def about():
   return "Hola!" 

@app.route('/user/<string:user>')
def user(user):
   return f"hello, {user}" 

@app.route('/numero/<int:num>')
def func(num):
   return f"el numero es, {num}"

@app.route('/suma/<int:num1>/<int:num2>')
def suma(num1, num2):
   return f"el numero es, {num1 + num2}"

@app.route('/user/<int:id>/<string:username>')
def username(id, username):
   return "ID: {} Nombre: {}".format(id,username)

@app.route('/suma/<float:n1>/<float:n2>')
def suma2(n1, n2):
   return "el numero es, {}".format(n1 + n2)

@app.route('/default/')
@app.route('/default/<string:dft>')
def func2(dft="sss"):
   return f"el valor de dft es: " + dft

if __name__ == '__main__':
   app.run(debug = True)