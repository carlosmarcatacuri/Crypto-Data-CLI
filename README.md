
# Crypto Data CLI

**Crypto Data CLI** es una aplicación para descargar y almacenar el histórico de precios de las principales criptomonedas (Bitcoin, Ethereum, Cardano) usando la API gratuita de CoinGecko. Los datos se guardan en archivos JSON y en una base de datos PostgreSQL, con agregados mensuales automáticos.

---

## 🚀 Características

- Descarga diaria automática de precios vía cron (3AM Madrid/Europa).
- Descarga manual para cualquier fecha y moneda soportada.
- Almacenamiento en archivos JSON y PostgreSQL.
- Agregados mensuales automáticos.
- CLI flexible para consultas y operaciones.

---

## 📦 Prerrequisitos

- [Podman](https://podman.io) y [Podman Compose](https://github.com/containers/podman-compose)
- Python 3.12+ (si ejecutas scripts manualmente fuera del contenedor)
- PostgreSQL (se instala vía contenedor)

---

## 🧱 Estructura del proyecto

```
├── src/                # Código fuente principal
│   ├── main.py         # CLI principal
│   ├── cli/            # Comandos CLI
│   ├── services/       # Integraciones externas (API, DB)
│   ├── transforms/     # Transformaciones de datos
│   └── utils/          # Utilidades
├── data/               # Archivos JSON descargados
├── sql/                # Scripts de base de datos
├── scripts/            # Scripts auxiliares
├── cron/               # Configuración de cron
├── Dockerfile          # Imagen principal
├── docker-compose.yml  # Orquestación de servicios
├── requirements.txt    # Dependencias Python
```

---

## 1️⃣ Clonar el repositorio

## 🧱 Entorno de desarrollo

A continuación se detallan los pasos necesarios para reproducir el entorno y ejecutar la aplicación.

---

### 1. Clonar el repositorio
```bash
git clone https://github.com/mutt-data-exams/Carlos-Marca-Exam.git
cd Carlos-Marca-Exam
```

---


## 2️⃣ Instalación de Podman y Podman Compose

> 💡 Esta sección solo es necesaria si **no tienes Podman instalado** en tu sistema.  
> Podman permite ejecutar contenedores sin necesidad de Docker.  
> Puedes instalar **Podman CLI o Podman Desktop** desde la página oficial:  
> 👉 [https://podman.io](https://podman.io)

Una vez instalado, verifica que la instalación se haya realizado correctamente:

```bash
podman --version
podman ps
# Ejemplo de salida:
# podman version 5.4.1
```

```bash
pip install podman-compose
podman-compose version
# podman-compose version 1.5.0
# podman version 5.4.1
```

---


## 3️⃣ Construcción y ejecución de la aplicación


Construye la imagen y levanta los servicios:

```bash
podman-compose build
podman-compose up -d
podman ps
```

Si todo está correcto deberías ver una salida similar a:

```
CONTAINER ID  IMAGE                                         COMMAND     CREATED         STATUS         PORTS                   NAMES
ffa46e5baefd  docker.io/library/postgres:15.4               postgres    ...  Up ...  0.0.0.0:5432->5432/tcp  postgres-db
00b7f9d46df8  localhost/carlos-marca-exam_app:latest        cron -f     ...  Up ...                          crypto-app
b1d876fce8c7  localhost/carlos-marca-exam_scheduler:latest  cron -f     ...  Up ...                          crypto-scheduler
```

---


La aplicación ya está en marcha y lista para ejecutarse según el horario previsto. Para comprobarlo manualmente, ejecuta:

```bash
podman-compose exec app /usr/local/bin/fetch_all.sh
```
Ejemplo de salida:

```
[2025-10-10T09:38:19+02:00] Fetch bitcoin for 2025-10-10
2025-10-10 09:38:19,475 | INFO | root | Llamando CoinGecko API: coin='bitcoin' 2025-10-10 (ddmmyyyy='10-10-2025')
2025-10-10 09:38:19,836 | INFO | root | Archivo guardado: /data/raw/2025-10-10/bitcoin_2025-10-10.json
OK /data/raw/2025-10-10/bitcoin_2025-10-10.json
2025-10-10 09:38:19,852 | INFO | root | Registro insertado: bitcoin - 2025-10-10
2025-10-10 09:38:19,858 | INFO | root | Aggregado mensual actualizado para bitcoin - 2025-10-10
Registro insertado y agregados actualizados para bitcoin (2025-10-10)
[2025-10-10T09:38:19+02:00] Fetch ethereum for 2025-10-10
2025-10-10 09:38:20,258 | INFO | root | Llamando CoinGecko API: coin='ethereum' 2025-10-10 (ddmmyyyy='10-10-2025')
2025-10-10 09:38:20,358 | INFO | root | Archivo guardado: /data/raw/2025-10-10/ethereum_2025-10-10.json
OK /data/raw/2025-10-10/ethereum_2025-10-10.json
2025-10-10 09:38:20,364 | INFO | root | Registro insertado: ethereum - 2025-10-10
2025-10-10 09:38:20,366 | INFO | root | Aggregado mensual actualizado para ethereum - 2025-10-10
Registro insertado y agregados actualizados para ethereum (2025-10-10)
[2025-10-10T09:38:20+02:00] Fetch cardano for 2025-10-10
2025-10-10 09:38:20,776 | INFO | root | Llamando CoinGecko API: coin='cardano' 2025-10-10 (ddmmyyyy='10-10-2025')
2025-10-10 09:38:20,900 | INFO | root | Archivo guardado: /data/raw/2025-10-10/cardano_2025-10-10.json
OK /data/raw/2025-10-10/cardano_2025-10-10.json
2025-10-10 09:38:20,909 | INFO | root | Registro insertado: cardano - 2025-10-10
2025-10-10 09:38:20,912 | INFO | root | Aggregado mensual actualizado para cardano - 2025-10-10
Registro insertado y agregados actualizados para cardano (2025-10-10)
```

En el log se observa que se llama a la API, se guarda el archivo JSON en la carpeta data/ y se actualizan las dos correspondientes.


### Ejecución manual de la CLI

Puedes lanzar la descarga para cualquier moneda y fecha:

```bash
podman-compose exec app python src/main.py fetch --coin bitcoin --date 2025-06-01 --store-db
podman-compose exec app python src/main.py fetch --coin ethereum --date 2025-06-01 --store-db
podman-compose exec app python src/main.py fetch --coin cardano --date 2025-06-01 --store-db
```

Consulta versión y estado:

```bash
podman-compose exec app python src/main.py version
podman-compose exec app python src/main.py health
```

---


## 4️⃣ Consultas en la base de datos

Podemos realizar consultas en nuestra base de datos para comprobar la información carga

```bash
podman-compose exec db psql -U postgres -d crypto_data -c "SELECT coin_id, date, price_usd FROM coin_daily_data ORDER BY id desc LIMIT 1;"
podman-compose exec db psql -U postgres -d crypto_data -c "SELECT coin_id, year, month, max_price, min_price FROM coin_monthly_aggregates ORDER BY id desc LIMIT 10;"
```

---


## 5️⃣ Apagado y limpieza de contenedores


Para detener todos los servicios y borrar los volúmenes:

```bash
podman-compose down -v
```

---

## 🛠️ Solución de problemas

- Si la API de CoinGecko falla, revisa el log del contenedor `crypto-app`.
- Si la base de datos no inicia, verifica los puertos y volúmenes.
- Para limpiar datos y reiniciar desde cero, elimina la carpeta `data/` y el volumen `pgdata`.

---

## 📑 Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo LICENSE para más detalles.

---

## 🌍 English Summary

This project downloads and stores daily price data for Bitcoin, Ethereum, and Cardano from the free CoinGecko API, saving results in JSON files and a PostgreSQL database. It runs automatically via cron (3AM Madrid/Europe) and can be triggered manually via CLI. See above for setup and usage instructions.
