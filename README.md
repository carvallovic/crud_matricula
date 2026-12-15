# Sistema de matrículas

Aplicación web sencilla para gestionar matrículas escolares. Permite listar, registrar, editar y eliminar matrículas almacenadas en MongoDB Atlas. Cada registro incluye nombre del estudiante, período, fecha, estado, arancel y observaciones.

## Requisitos

- Python 3.10 o posterior
- Git
- Una cuenta de MongoDB Atlas y un clúster activo
- ngrok solo si se quiere compartir la aplicación por Internet

## Descargar el proyecto

```bash
git clone https://github.com/carvallovic/crud_matricula.git
cd crud_matricula
```

## Preparar el entorno

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install Flask pymongo
```

Si PowerShell no permite activar el entorno virtual, abre una nueva terminal o ejecuta Python y pip desde `.venv\Scripts\` directamente.

### macOS o Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install Flask pymongo
```

`bson` viene incluido con PyMongo; no es necesario instalar un paquete separado llamado `bson`.

## Configurar MongoDB Atlas

1. Crea y activa un clúster en MongoDB Atlas.
2. Crea un usuario de base de datos y obtén la URI desde **Connect → Drivers**.
3. En **Network Access**, permite la IP pública del computador donde se ejecutará Flask.
4. En `app.py`, reemplaza la URI entregada a `MongoClient(...)` por la URI de tu propio clúster. Si la contraseña contiene caracteres especiales, codifícala para URL.

La aplicación usa la base de datos `Colegio` y la colección `Matriculas`; MongoDB puede crear la colección al guardar el primer registro.

> **Credenciales:** no publiques una URI con usuario y contraseña. La URI que estaba configurada en este proyecto quedó expuesta; rota esa contraseña en Atlas antes de usarla y no subas credenciales nuevas a Git.

## Ejecutar localmente

Con el entorno virtual activo:

```bash
python app.py
```

Abre <http://127.0.0.1:5000>.

## Compartir temporalmente con ngrok

1. Instala ngrok desde <https://ngrok.com/download> y crea una cuenta.
2. En una terminal, configura el token de autenticación indicado por ngrok:

   ```bash
   ngrok config add-authtoken <TU_TOKEN_DE_NGROK>
   ```

3. Antes de exponer la aplicación, cambia `app.run(debug=True)` a `app.run(debug=False)` en `app.py`.
4. Inicia Flask con `python app.py`.
5. En otra terminal, inicia el túnel:

   ```bash
   ngrok http 5000
   ```

6. Abre en el navegador la dirección HTTPS que muestra ngrok. El enlace funciona mientras Flask y ngrok sigan ejecutándose; en el plan gratuito puede cambiar al iniciar otro túnel.

ngrok expone el sitio web, pero no cambia la conexión de Flask a MongoDB. Atlas debe permitir la IP pública del computador que ejecuta Flask.

> **Importante:** la aplicación no tiene autenticación y permite consultar, editar y eliminar matrículas. No la publiques con datos reales ni la uses como sistema de producción. Desactivar el modo debug no añade autenticación ni convierte el servidor de desarrollo de Flask en un servidor de producción.

## Solución de problemas

- **`ServerSelectionTimeoutError` o fallo de TLS:** verifica que el clúster esté activo, que Atlas permita la IP pública actual y que la red no bloquee conexiones salientes al puerto `27017`.
- **Error de autenticación de MongoDB:** confirma el usuario y contraseña de base de datos de la URI; si la contraseña contiene caracteres especiales, codifícala para URL.
- **No abre `127.0.0.1:5000`:** confirma que Flask sigue ejecutándose y que la terminal no muestra un error.
- **Ngrok no conecta:** confirma que Flask responde localmente en el puerto `5000` y que ngrok está autenticado.
