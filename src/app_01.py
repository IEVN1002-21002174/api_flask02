from flask import Flask, render_template, request
from flask import make_response, jsonify, json
import forms
import math

app = Flask(__name__)

@app.route('/index')
def index():
   titulo = "pagina de Inicio"
   listado = ['Python', 'Flask', 'pa']
   return render_template('index.html', titulo = titulo, listado = listado) 

@app.route('/calculos', methods = ['GET', 'POST'])
def about():
   if request.method == 'POST':
      numero1 = request.form['numero1']
      numero2 = request.form['numero2']
      suma = int(numero1) + int(numero2)
      op = request.form['operacion']
      if op == 'suma':
         res = int(numero1) + int(numero2)
      if op == 'resta':
         res = int(numero1) - int(numero2)
      if op == 'multiplicacion':
         res = int(numero1) * int(numero2)
      if op == 'divicion':
         res = int(numero1) / int(numero2)
      return render_template('calculos.html',op = op, res = res, numero1 = numero1, numero2 = numero2)
   return render_template('calculos.html')

@app.route('/distancia', methods = ['GET', 'POST'])
def distancia():
   if request.method == 'POST':
      X1 = request.form['X1']
      X2 = request.form['X2']
      Y1 = request.form['Y1']
      Y2 = request.form['Y2']
      dfx = int(X2) - int(X1)
      dfy = int(Y2) - int(Y1)
      res = ((dfx**2) + (dfy**2))   
      res = res ** 0.5
      return render_template('distancia.html', res = res, X1 = X1, X2 = X2, Y1 = Y1, Y2 = Y2)
   return render_template('distancia.html')

@app.route('/Alumnos', methods = ['GET', 'POST'])
def alumnos():
   mat = 0
   nom = ""
   apell = ""
   email = ""
   tem = []
   estudiantes = []
   datos = {}
   
   alumno_clas = forms.userForm(request.form)
   if request.method == 'POST' and alumno_clas.validate():
      if request.form.get("btnElimina")=='eliminar':
         response = make_response(render_template('Alumnos.html',))
         response.delete_cookie('usuario')
      mat = alumno_clas.matricula.data
      nom = alumno_clas.nombre.data
      apell = alumno_clas.apellido.data
      email = alumno_clas.correo.data
      
      datos={'matricula':mat,'nombre':nom.rstrip(),'apellido':apell.rstrip(),'email':email.rstrip()}
      data_str = request.cookies.get("usuario")
      if not data_str:
         return "No hay cookie guardada", 404
        #estudiantes = json.loads(data_str)
        #estudiantes.append(datos)  
   response=make_response(render_template('Alumnos.html',
            form=alumno_clas, mat=mat, nom=nom, apell=apell, email=email))
    
   if request.method!= 'GET':
      response.set_cookie('usuario', json.dumps(tem))
   return response

@app.route("/get_cookie")
def get_cookie():
     
    data_str = request.cookies.get("usuario")
    if not data_str:
        return "No hay cookie guardada", 404
 
    estudiantes = json.loads(data_str)
 
    return jsonify(estudiantes)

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

@app.route('/prueba')
def func():
   return '''
      <html lang="en">
      <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <meta http-equiv="X-UA-Compatible" content="ie=edge">
      <title>HTML 5 Boilerplate</title>
      <link rel="stylesheet" href="style.css">
      </head>
         <body>
            <script src="index.js"></script>
         </body>
      </html>
      '''

@app.route('/examen_pizzas', methods = ['GET', 'POST'])
def examen_pizzas():
   from datetime import datetime
   
   nombre = ""
   direccion = ""
   telefono = ""
   tamano_sel = ""
   ingredientes_sel = []
   num_pizzas = 0
   pedidos = []
   ventas_dia = []
   venta_total_dia = 0
   mensaje = ""
   datos = {}
   
   pizza_form = forms.PizzaForm(request.form)
   
   #cookies
   pedidos_str = request.cookies.get('pedidos_pizza')
   if pedidos_str:
      try:
         pedidos = json.loads(pedidos_str)
      except:
         pedidos = []
   
   ventas_str = request.cookies.get('cookie_ventas')
   if ventas_str:
      try:
         ventas_dia = json.loads(ventas_str)
         venta_total_dia = sum(venta.get('total', 0) for venta in ventas_dia)
      except:
         ventas_dia = []
   
   if request.method == 'POST':
      if request.form.get("btnQuitar") == 'quitar':
         if pedidos:
            pedidos.pop()
      
      elif request.form.get("btnTerminar") == 'terminar':
         if not pedidos:
            mensaje = "No hay pedidos para terminar. Agregue al menos un pedido."
         else:
            nombre = pizza_form.nombre.data if pizza_form.nombre.data else ""
            direccion = pizza_form.direccion.data if pizza_form.direccion.data else ""
            telefono = pizza_form.telefono.data if pizza_form.telefono.data else ""
            
            if not nombre or not direccion or not telefono:
               mensaje = "Por favor complete todos los datos del cliente."
            else:
               # Calcular total del pedido
               total_pedido = sum(pedido['subtotal'] for pedido in pedidos)
               
               fecha_actual = datetime.now().strftime('%d-%m-%Y')
               datos = {
                  'nombre': nombre.rstrip(),
                  'direccion': direccion.rstrip(),
                  'telefono': telefono.rstrip(),
                  'fecha': fecha_actual,
                  'total': total_pedido
               }
               
               ventas_dia.append(datos)
               venta_total_dia = sum(v.get('total', 0) for v in ventas_dia)
               
               # Borrara pedidos
               pedidos = []
               mensaje = f"Pedido terminado. Total a pagar: ${total_pedido}"
      
      elif request.form.get("btnAgregar") == 'agregar' and pizza_form.validate():
         
         # Calcular subtotal
         tamano_precio = int(pizza_form.tamano.data)  
         ingredientes_seleccionados = []
         if pizza_form.jamon.data:
            ingredientes_seleccionados.append('Jamon $10')
         if pizza_form.pina.data:
            ingredientes_seleccionados.append('Piña $10')
         if pizza_form.champinones.data:
            ingredientes_seleccionados.append('Champiñones $10')
         
         #total de ingredientes
         ingredientes_precio = len(ingredientes_seleccionados) * 10
         
         # Número de pizzas
         num_pizzas = int(pizza_form.num_pizzas.data)
         
         # Subtotal
         precio_por_pizza = tamano_precio + ingredientes_precio
         subtotal = precio_por_pizza * num_pizzas
         
         # Para crear pedido
         datos = {
            'tamano': dict(pizza_form.tamano.choices).get(pizza_form.tamano.data),
            'ingredientes': ', '.join(ingredientes_seleccionados) if ingredientes_seleccionados else 'Ninguno',
            'num_pizzas': num_pizzas,
            'subtotal': subtotal
         }
         
         pedidos.append(datos)
   
   response = make_response(render_template('Examen_p2.html',
            form=pizza_form, 
            pedidos=pedidos, 
            ventas_dia=ventas_dia, 
            venta_total_dia=venta_total_dia,
            mensaje=mensaje))
   
   if request.method != 'GET':
      response.set_cookie('pedidos_pizza', json.dumps(pedidos))
      response.set_cookie('cookie_ventas', json.dumps(ventas_dia))
   
   return response

@app.route("/get_cookie_ventas")
def get_cookie_ventas():
     
    data_str = request.cookies.get("cookie_ventas")
    if not data_str:
        return "No hay cookie guardada", 404
 
    ventas = json.loads(data_str)
 
    return jsonify(ventas)
      

if __name__ == '__main__':
   app.run(debug = True)