-- Tabla de auditoría para registrar acciones de usuario
CREATE TABLE IF NOT EXISTS Auditoria (
    AuditoriaID INTEGER PRIMARY KEY AUTOINCREMENT,
    UsuarioID INTEGER,
    Accion TEXT NOT NULL,
    Descripcion TEXT,
    FechaHora DATETIME NOT NULL,
    FOREIGN KEY (UsuarioID) REFERENCES Usuarios(UsuarioID)
);
