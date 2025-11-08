from wtforms import Form
from wtforms import StringField, PasswordField, EmailField, BooleanField, SubmitField, IntegerField, RadioField, SelectMultipleField
from wtforms import validators

class userForm(Form):
    matricula = IntegerField("Matricula",[
        validators.DataRequired(message='Campo Requerido')
    ])
    nombre = StringField("Nombre",[
        validators.DataRequired(message='Campo Requerido')
    ])
    apellido = StringField("Apellido",[
        validators.DataRequired(message='Campo Requerido')
    ])
    correo = EmailField("Correo",[
        validators.DataRequired(message='Campo Requerido')
    ])

class PizzaForm(Form):
    nombre = StringField("Nombre", [
        validators.DataRequired(message='Campo Requerido')
    ])
    direccion = StringField("Direccion", [
        validators.DataRequired(message='Campo Requerido')
    ])
    telefono = StringField("Telefono", [
        validators.DataRequired(message='Campo Requerido')
    ])
    tamano = RadioField("Tamaño Pizza", choices=[
        ('40', 'Chica $40'),
        ('80', 'Mediana $80'),
        ('120', 'Grande $120')
    ], default='40')
    jamon = BooleanField("Jamon $10", default=False)
    pina = BooleanField("Piña $10", default=False)
    champinones = BooleanField("Champiñones $10", default=False)
    num_pizzas = IntegerField("Num. de Pizzas", [
        validators.DataRequired(message='Campo Requerido'),
        validators.NumberRange(min=1, message='Debe ser mayor a 0')
    ])