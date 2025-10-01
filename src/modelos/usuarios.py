class Usuarios:
    def __init__(self, UsuarioID=None, Nombre="", Apellido="", Email="", Telefono="", Rol="", Estado="", PasswordHash="", Salt="", FechaCreacion="", UltimoAcceso="", *args):
        self.UsuarioID = UsuarioID
        self.Nombre = Nombre
        self.Apellido = Apellido
        self.Email = Email
        self.Telefono = Telefono
        self.Rol = Rol
        self.Estado = Estado
        self.PasswordHash = PasswordHash
        self.Salt = Salt
        self.FechaCreacion = FechaCreacion
        self.UltimoAcceso = UltimoAcceso


