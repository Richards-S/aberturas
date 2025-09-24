class Usuario:
    def __init__(
        self,
        UsuarioID,
        Nombre,
        Apellido,
        Email,
        Telefono,
        Rol,
        Estado,
        PasswordHash,
        Salt,
        FechaCreacion,
        UltimoAcceso,
        IntentosFallidos,
        BloqueadoHasta,
    ):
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
        self.IntentosFallidos = IntentosFallidos
        self.BloqueadoHasta = BloqueadoHasta
