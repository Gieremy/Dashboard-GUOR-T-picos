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
- Docker Compose (opcional)
- Cuenta en Supabase
- Cuenta en Airtable
- Variables de entorno configuradas

### Setup Local (Sin Docker)
```bash
# Clonar repositorio
git clone https://github.com/Gieremy/Dashboard-GUOR-T-picos.git
cd Dashboard-GUOR-T-picos

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
# Copia el archivo .env con tus credenciales de Airtable y Supabase
# AIRTABLE_API_KEY, AIRTABLE_BASE_ID, SUPABASE_URL, SUPABASE_KEY, etc.

# Iniciar el dashboard
bash run.sh
# O directamente:
streamlit run dashboard/app.py
```

El dashboard estará disponible en: **http://localhost:8501**

### Con Docker Compose
```bash
# Asegúrate de tener Docker y Docker Compose instalados
docker-compose up --build

# El dashboard estará en http://localhost:8501
```

## 📊 Características

### Pipeline ETL
- ✅ Extracción automática desde Airtable
- ✅ Transformación y limpieza de datos
- ✅ Carga incremental a Supabase
- ✅ Programación automática (cada hora)

### Dashboard
- ✅ KPIs de ventas en tiempo real
- ✅ Análisis de inventario
- ✅ Gestión de clientes
- ✅ Reportes de productos
- ✅ Sincronización en vivo con Airtable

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