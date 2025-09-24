import sqlite3
from database.db_utils import insertar_si_no_existe  # Asegurate de tener esta función en db_utils.py

def crear_tablas():
    conn = sqlite3.connect("proyecto_aberturas.db")
    with conn:
        # Tabla Usuarios
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Usuarios (
                UsuarioID INTEGER PRIMARY KEY AUTOINCREMENT,
                Nombre TEXT NOT NULL,
                Apellido TEXT NOT NULL,
                Email TEXT NOT NULL UNIQUE,
                Telefono TEXT,
                Rol TEXT NOT NULL,
                Estado TEXT NOT NULL,
                PasswordHash TEXT NOT NULL,
                Salt TEXT NOT NULL,
                FechaCreacion TEXT NOT NULL,
                UltimoAcceso TEXT NOT NULL,
                IntentosFallidos INTEGER DEFAULT 0,
                BloqueadoHasta TEXT
            );
        """)

        # Tabla Clientes
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Clientes (
                ClienteID INTEGER PRIMARY KEY AUTOINCREMENT,
                Nombre TEXT NOT NULL,
                CUIT_DNI TEXT NOT NULL UNIQUE,
                Estado TEXT NOT NULL,
                FechaAlta TEXT NOT NULL
            );
        """)

        # Tabla Proveedores
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Proveedores (
                ProveedorID INTEGER PRIMARY KEY AUTOINCREMENT,
                Nombre TEXT NOT NULL,
                Telefono TEXT,
                Email TEXT,
                Estado TEXT NOT NULL
            );
        """)

        # Tabla Materiales
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Materiales (
                MaterialID INTEGER PRIMARY KEY AUTOINCREMENT,
                CodigoMaterial TEXT NOT NULL UNIQUE,
                Nombre TEXT NOT NULL,
                ProveedorID INTEGER,
                Precio REAL DEFAULT 0,
                Estado TEXT NOT NULL,
                FOREIGN KEY (ProveedorID) REFERENCES Proveedores(ProveedorID)
            );
        """)

        # Tabla ProductosTerminados
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ProductosTerminados (
                ProductoID INTEGER PRIMARY KEY AUTOINCREMENT,
                Nombre TEXT NOT NULL,
                Alto REAL,
                Ancho REAL,
                Precio REAL DEFAULT 0,
                Estado TEXT NOT NULL
            );
        """)

        # Tabla Presupuestos
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Presupuestos (
                PresupuestoID INTEGER PRIMARY KEY AUTOINCREMENT,
                ClienteID INTEGER NOT NULL,
                Estado TEXT NOT NULL,
                TotalEstimado REAL,
                FechaCreacion TEXT NOT NULL,
                FOREIGN KEY (ClienteID) REFERENCES Clientes(ClienteID)
            );
        """)

        # Tabla DetallePresupuesto
        conn.execute("""
            CREATE TABLE IF NOT EXISTS DetallePresupuesto (
                DetalleID INTEGER PRIMARY KEY AUTOINCREMENT,
                PresupuestoID INTEGER NOT NULL,
                TipoItem TEXT NOT NULL CHECK (TipoItem IN ('material', 'producto')),
                ItemID INTEGER NOT NULL,
                Cantidad REAL NOT NULL CHECK (Cantidad > 0),
                PrecioUnitario REAL NOT NULL CHECK (PrecioUnitario > 0),
                Subtotal REAL NOT NULL,
                FOREIGN KEY (PresupuestoID) REFERENCES Presupuestos(PresupuestoID)
            );
        """)

        # Tabla Ventas
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Ventas (
                VentaID INTEGER PRIMARY KEY AUTOINCREMENT,
                PresupuestoID INTEGER NOT NULL,
                Fecha TEXT NOT NULL,
                Total REAL,
                FOREIGN KEY (PresupuestoID) REFERENCES Presupuestos(PresupuestoID)
            );
        """)

        # Tabla Facturas
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Facturas (
                FacturaID INTEGER PRIMARY KEY AUTOINCREMENT,
                VentaID INTEGER NOT NULL,
                EstadoPago TEXT NOT NULL,
                MontoTotal REAL,
                FechaEmision TEXT NOT NULL,
                FOREIGN KEY (VentaID) REFERENCES Ventas(VentaID)
            );
        """)

        # Tabla Auditoria
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Auditoria (
                AuditoriaID INTEGER PRIMARY KEY AUTOINCREMENT,
                UsuarioID INTEGER,
                Accion TEXT NOT NULL,
                Descripcion TEXT,
                FechaHora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (UsuarioID) REFERENCES Usuarios(UsuarioID)
            );
        """)

        # Tabla TareasSistema
        conn.execute("""
            CREATE TABLE IF NOT EXISTS TareasSistema (
                TareaID INTEGER PRIMARY KEY AUTOINCREMENT,
                Modulo TEXT NOT NULL,
                Descripcion TEXT NOT NULL,
                Estado TEXT NOT NULL CHECK (Estado IN ('✅', '🔧')),
                FechaUltimaActualizacion TEXT DEFAULT CURRENT_TIMESTAMP
            );
        """)

        # Tabla ConfiguracionNegocio
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ConfiguracionNegocio (
                ConfigID INTEGER PRIMARY KEY AUTOINCREMENT,
                NombreNegocio TEXT NOT NULL,
                Direccion TEXT,
                Telefono TEXT,
                Email TEXT,
                IVA REAL DEFAULT 21.0,
                Moneda TEXT DEFAULT 'ARS'
            );
        """)

        # Tabla ConfiguracionSistema
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ConfiguracionSistema (
                SistemaID INTEGER PRIMARY KEY AUTOINCREMENT,
                RutaBackups TEXT,
                RutaExportaciones TEXT,
                TemaVisual TEXT DEFAULT 'claro',
                Idioma TEXT DEFAULT 'es',
                ModoDesarrollador INTEGER DEFAULT 0
            );
        """)

        # Insertar configuración por defecto si no existe
        insertar_si_no_existe(
            conn,
            "ConfiguracionNegocio",
            "NombreNegocio, Direccion, Telefono, Email",
            ("Mi Negocio", "", "", "")
        )

        insertar_si_no_existe(
            conn,
            "ConfiguracionSistema",
            "RutaBackups, RutaExportaciones, TemaVisual, Idioma, ModoDesarrollador",
            ("./backups", "./exportaciones", "claro", "es", 0)
        )

    print("✅ Tablas creadas correctamente.")

if __name__ == "__main__":
    crear_tablas()
    