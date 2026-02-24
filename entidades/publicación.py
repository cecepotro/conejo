from entidades.usuario import Usuario
from entidades.comentario import Comentario
from datetime import datetime

class Publicación:

    def __init__(self, título: str, descripción: str, fecha: datetime, usuario: Usuario, comentarios: list[Comentario]):
        self.título = título
        self.descripción = descripción
        self.fecha = fecha
        self.usuario = usuario
        self.comentarios = comentarios
