## 🧱 Environment Setup

This project was developed and tested locally using **VSCode** and a virtual environment created with **Python 3.12.9**.  
Below are the steps to reproduce the environment and run the code on any machine.

---

### 🔹 1. Clone the repository
```bash
git clone https://github.com/muttdata/data-engineer-exam-carlosmarca.git
cd data-engineer-exam-carlosmarca
pip install -r requirements.txt
```

### 2. Docker / podman
Con podman no hace falta instalar las librerías en mi máquina, ya se instalan automáticamente en la imagen de podman
Solo se debe ejecutar y crear la imagen a partir del Dockerfile de este proyecto

``` bash 
podman build -t crypto-app:py312 .  
```

podman run --rm -it -v "${PWD}\data:/data" --env-file "${PWD}\.env" crypto-app:py312 python src/main.py fetch --coin bitcoin --date 2017-12-30 --out-dir /data
lanzo este comando de test que ejecuta la API y guarda los datos en un fichero JSON en la máquina en local

levantamos la base datos 
podman-compose up -d db

comprobamos que funciona correctamente la conexión a la base de datos
podman exec -it postgres-db psql -U postgres -d crypto_data -c "\dt"

podman-compose build app
podman-compose up -d db 


podman-compose run --rm app python src/main.py fetch --coin bitcoin --date 2025-01-01 --out-dir /data --store-db
podman-compose run --rm app python src/main.py fetch --coin bitcoin --date 2025-01-02 --out-dir /data --store-db
podman-compose run --rm app python src/main.py fetch --coin bitcoin --date 2025-01-03 --out-dir /data --store-db

