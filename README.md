## 🧱 Entorno de desarrollo

Este proyecto ha sido desarrollado y testeado en **VSCode** con **Python 3.12.9**.  
A continuación se detallan los pasos necesarios para reproducir el entorno y ejecutar la aplicación.

---

### 🔹 1. Clonar el repositorio
```bash
git clone https://github.com/mutt-data-exams/Carlos-Marca-Exam.git
cd Carlos-Marca-Exam
```

---

### 🔹 2. Instalación de Podman y Podman Compose
> 💡 Solo es necesario si aún no tienes instalado Podman en tu sistema.

```bash
pip install podman
pip install podman-compose
```

---

### 🔹 3. Construcción de imágenes y despliegue de la base de datos

Primero levantamos el contenedor de PostgreSQL:

```bash
podman-compose up -d db
```

Verifica que las tablas se hayan creado correctamente:

```bash
podman-compose exec db psql -U postgres -d crypto_data -c "\dt"
```

Si todo está correcto deberías ver una salida similar a:

```
                 List of relations
 Schema |          Name           | Type  |  Owner
--------+-------------------------+-------+----------
 public | coin_daily_data         | table | postgres
 public | coin_monthly_aggregates | table | postgres
(2 rows)
```

Ahora construimos la imagen de la aplicación:

```bash
podman build -t crypto-app:py312 .
```

---

### 🔹 4. Levantar la aplicación CLI

Ejecuta el build del servicio y realiza un chequeo de salud:

```bash
podman-compose build app
podman-compose run --rm app python src/main.py healthcheck
```

Si todo funciona correctamente deberías ver:

```
healthy
```

---

### 🔹 5. Ejecución del comando principal (ETL)

Con la aplicación funcionando, puedes extraer, transformar y cargar datos desde la API de CoinGecko:

```bash
podman-compose run --rm app python src/main.py fetch --coin bitcoin --date 2025-08-04 --store-db
```

Esto descargará la información histórica del día indicado, guardará el JSON en `/data/raw/...`  
y almacenará los resultados en la base de datos PostgreSQL.

---

### 🔹 6. Apagado y limpieza de contenedores

Para detener todos los servicios:

```bash
podman-compose down
```
