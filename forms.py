from wtforms import Form
from wtforms import StringField, PasswordField, EmailField, BooleanField, SubmitField, IntegerField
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