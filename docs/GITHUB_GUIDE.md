# Guía para subir a GitHub

## Inicializar repositorio

```bash
git init
git add .
git commit -m "Initial commit - VestaMarket Kafka KRaft Dockerized Lakehouse"
```

## Crear repositorio remoto

En GitHub crear un repositorio llamado:

```text
vestamarket-kafka-kraft-dockerized
```

## Conectar remoto

```bash
git remote add origin https://github.com/TU_USUARIO/vestamarket-kafka-kraft-dockerized.git
git branch -M main
git push -u origin main
```

## Recomendación

No subir datos generados masivos. El `.gitignore` excluye salidas de Bronze, Silver y Gold, dejando solo las carpetas base.
