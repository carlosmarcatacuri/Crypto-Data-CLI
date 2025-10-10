## Aplicación CLI

La siguiente aplicación está lista y desarrollada para cargar información de la API gratuita CoinGecko de 3 criptomonedas principales: bitcoin, ethereum y cardano.
Cada día a las 3AM Madrid/Europa se actualizarán las tablas correspondientes a estas criptomonedas.
El proceso también se puede ejecutar manualmente para el día y criptomoneda de tu preferencia, siempre y cuando la API gratuita lo permita ya que tiene limitado un rango de fechas disponible.

## 🧱 Entorno de desarrollo

A continuación se detallan los pasos necesarios para reproducir el entorno y ejecutar la aplicación.

---

### 1. Clonar el repositorio
```bash
git clone https://github.com/mutt-data-exams/Carlos-Marca-Exam.git
cd Carlos-Marca-Exam
```

---

### 2. Instalación de Podman y Podman Compose

> 💡 Esta sección solo es necesaria si **no tienes Podman instalado** en tu sistema.  
> Podman permite ejecutar contenedores sin necesidad de Docker.  
> Puedes instalar **Podman CLI o Podman Desktop** desde la página oficial:  
> 👉 [https://podman.io](https://podman.io)

Una vez instalado, verifica que la instalación se haya realizado correctamente:

```bash
podman --version
# Ejemplo de salida:
# podman version 5.4.1
```

```bash
pip install podman-compose
```

---

### 3. Aplicación

Primero construimos la imagen a partir del dockerfile

```bash
podman-compose build
```

Levantamos la aplicación en segundo plano y comprobamos que este corriendo

```bash
podman-compose up -d
podman ps
```

Si todo está correcto deberías ver una salida similar a:

```
CONTAINER ID  IMAGE                                         COMMAND     CREATED         STATUS         PORTS                   NAMES
ffa46e5baefd  docker.io/library/postgres:15.4               postgres    21 seconds ago  Up 19 seconds  0.0.0.0:5432->5432/tcp  postgres-db
00b7f9d46df8  localhost/carlos-marca-exam_app:latest        cron -f     20 seconds ago  Up 18 seconds                          crypto-app
b1d876fce8c7  localhost/carlos-marca-exam_scheduler:latest  cron -f     20 seconds ago  Up 17 seconds                          crypto-scheduler
```

---

En este punto la aplicación ya está en marcha y lista para ejecutarse según el horario previsto. Pero como no queremos esperar hasta las 3AM Madrid para comprobarlo, lanzamos el script manualmente para su comprobacón.


```bash
podman-compose exec app /usr/local/bin/fetch_all.sh
```
Nos devolverá una salida similar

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

Además para lanzarlo con otros parámetros podemos usar

```bash
podman-compose exec app python src/main.py fetch --coin bitcoin --date 2025-06-01 --store-db
podman-compose exec app python src/main.py fetch --coin ethereum --date 2025-06-01 --store-db
podman-compose exec app python src/main.py fetch --coin cardano --date 2025-06-01 --store-db
```

---

### 5. Consultas base de datos

Podemos realizar consultas en nuestra base de datos para comprobar la información carga

```bash
podman-compose exec db psql -U postgres -d crypto_data -c "SELECT coin_id, date, price_usd FROM coin_daily_data ORDER BY id desc LIMIT 1;"
podman-compose exec db psql -U postgres -d crypto_data -c "SELECT coin_id, year, month, max_price, min_price FROM coin_monthly_aggregates ORDER BY id desc LIMIT 10;"
```

---

### 🔹 6. Apagado y limpieza de contenedores

Para detener todos los servicios y borrar los volúmenes:

```bash
podman-compose down -v
```
