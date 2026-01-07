import os

# URL completa de conexión a la base de datos PostgreSQL
DB_USER = os.getenv('DB_USER', 'postgres.nppyprueiectevrrgvnj')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'XpnAp8OjVhIx2LhR')
DB_HOST = os.getenv('DB_HOST', 'aws-0-us-west-2.pooler.supabase.com')
DB_PORT = os.getenv('DB_PORT', '6543')
DB_NAME = os.getenv('DB_NAME', 'postgres')
#DB_SCHEMA = os.getenv('DB_SCHEMA', 'public')


SQLALCHEMY_DATABASE_URI = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?sslmode=require"

# Agrega esto para forzar SSL y mantener la conexión viva
SQLALCHEMY_ENGINE_OPTIONS = {
    "connect_args": {
        "sslmode": "require"
    },
    "pool_pre_ping": True, # Verifica si la conexión sigue viva antes de usarla
    "pool_recycle": 300,    # Reinicia las conexiones cada 5 minutos
}

#?options=-csearch_path%3D{DB_SCHEMA}"
print(f"DEBUG: Conectando a {DB_HOST}:{DB_PORT}")

SQLALCHEMY_TRACK_MODIFICATIONS = False

# Clave secreta para Flask (sessions, seguridad, etc.)
SECRET_KEY = os.getenv('SECRET_KEY', 'una_clave_secreta_para_tu_app')
