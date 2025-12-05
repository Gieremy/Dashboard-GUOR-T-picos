# 📊 GUOR Analytics Dashboard

> Sistema de Business Intelligence para Modas y Estilos GUOR S.A.C.

## 🎯 Descripción

Dashboard analítico que integra datos desde SmartSuite, procesa mediante pipeline ETL en Python, almacena en Supabase (PostgreSQL) y visualiza mediante interfaz interactiva con Streamlit.

## 🏗️ Arquitectura
```
SmartSuite API → Python ETL → Supabase → Streamlit Dashboard
```

## 🛠️ Tecnologías

- **Backend ETL**: Python 3.11
- **Base de Datos**: Supabase (PostgreSQL)
- **Dashboard**: Streamlit
- **Contenedores**: Docker & Docker Compose
- **CI/CD**: GitHub Actions

## 🚀 Instalación

### Prerrequisitos
- Python 3.11+
- Docker (opcional)
- Cuenta en Supabase
- Cuenta en SmartSuite

### Setup Local
```bash
# Clonar repositorio
git clone https://github.com/TU-USUARIO/guor-analytics-dashboard.git
cd guor-analytics-dashboard

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus credenciales

# Ejecutar migraciones
python scripts/run_migrations.py

# Iniciar dashboard
streamlit run dashboard/app.py
```

### Con Docker
```bash
docker-compose up -d
```

## 📊 Características

### Pipeline ETL
- ✅ Extracción automática desde SmartSuite
- ✅ Transformación y limpieza de datos
- ✅ Carga incremental a Supabase
- ✅ Programación automática (cada hora)

### Dashboard
- ✅ KPIs de ventas en tiempo real
- ✅ Análisis de inventario
- ✅ Gestión de clientes
- ✅ Reportes de productos

## 📁 Estructura del Proyecto
```
guor-analytics-dashboard/
├── scripts/              # Scripts ETL
├── database/            # Migraciones SQL
├── dashboard/           # Aplicación Streamlit
├── tests/              # Tests unitarios
└── docs/               # Documentación
```

## 🧪 Testing
```bash
pytest tests/ -v --cov
```

## 📚 Documentación

Ver [docs/](./docs) para documentación detallada.

## 👤 Autor

**Gieremy Daniel Barzola**
- GitHub: [@tu-usuario](https://github.com/tu-usuario)

## 📄 Licencia

MIT License