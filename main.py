from entidades.publicación import Publicación
from datetime import datetime
from entidades.usuario import Usuario
from entidades.comentario import Comentario

user = Usuario("Brayan",
               "brayanci777",
               "brayan@gmail.com")


user2 = Usuario("Gael Rdz",  "gael001", "gael@correo.com")
user3 = Usuario("Silman", "silll11", "silman@outlook.com")

comentario1 = Comentario("Qué bueno jajaj",
                         2,
                         30,
                         user2,
                         datetime.now())
                         
comentario2 = Comentario("¿Por qué no invitaste?",
                         100,
                         200,
                         user3,
                         datetime.now())

comentarios = [comentario1, comentario2]

publi1 = Publicación("Aquí en la playa", 
                     "Estoy en la playa del Carmen tomando el sol jaja",
                     datetime.now(),
                     user,
                     comentarios)

print("hola")