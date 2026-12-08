# Hola Mundo - Práctica Final DevOps CI/CD

Aplicación web "Hola mundo" en Python con Flask, con integración y despliegue continuos mediante GitHub Actions.

## Enlaces de entrega

- Repositorio: https://github.com/EstebanITLA/Hola-Mundo
- Imagen en Docker Hub: https://hub.docker.com/r/esteban20210222/hola-mundo
- Aplicación en producción (Render): _pega aquí la URL pública de Render_

## Estructura

```
.github/workflows/ci-cd.yml   Pipeline de GitHub Actions
tests/test_app.py             Prueba unitaria
app.py                        Aplicación Flask
requirements.txt              Dependencias
Dockerfile                    Imagen de Docker
```

## Ejecutar localmente

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
python app.py            # http://localhost:10000
```

Con Docker:

```bash
docker build -t hola-mundo .
docker run -p 10000:10000 hola-mundo
```

## Pipeline (`.github/workflows/ci-cd.yml`)

| Etapa | Cuándo corre | Qué hace |
|---|---|---|
| `test` | Pull request y push a `main` | Instala dependencias y ejecuta la prueba unitaria |
| `publish-and-deploy` | Solo push a `main`, si `test` pasó | Inicia sesión en Docker Hub, construye y sube la imagen (`latest` y SHA del commit), y llama al deploy hook de Render |

## Configuración requerida en GitHub (Settings > Secrets and variables > Actions)

- Variable `DOCKERHUB_USERNAME`: `esteban20210222`
- Secret `DOCKERHUB_TOKEN`: token de acceso de Docker Hub
- Secret `RENDER_DEPLOY_HOOK_URL`: deploy hook del servicio en Render
