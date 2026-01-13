# 🐳 Docker Quick Start - autocompletecv

Esta guía te ayudará a levantar **autocompletecv** con Docker Desktop usando **Ollama + llama3** localmente.

---

## 🚀 Inicio Rápido (TL;DR)

```bash
# 1. Iniciar todo con un comando
./start.sh

# 2. Abrir el navegador
# http://localhost:5173
```

¡Eso es todo! El script automáticamente:
- ✅ Crea el archivo `.env`
- ✅ Inicia todos los servicios Docker
- ✅ Descarga el modelo llama3
- ✅ Espera a que todo esté listo

---

## 📋 Requisitos Previos

1. **Docker Desktop** instalado y corriendo
   - macOS: https://www.docker.com/products/docker-desktop/
   - Asegúrate de que Docker Desktop esté iniciado

2. **Suficiente espacio en disco**
   - Ollama + llama3: ~4-5 GB
   - PostgreSQL, Redis, aplicación: ~2 GB
   - **Total recomendado: ~10 GB libres**

---

## 🐳 Servicios Docker

El `docker-compose.yml` levanta **5 servicios**:

| Servicio | Puerto | Descripción |
|----------|--------|-------------|
| **Ollama** | 11434 | LLM local (llama3) |
| **PostgreSQL** | 5432 | Base de datos |
| **Redis** | 6379 | Cache y sesiones |
| **Backend** | 8000 | API FastAPI |
| **Frontend** | 5173 | UI React |

---

## 🔧 Configuración Manual (si no usas start.sh)

### 1. Crear archivo .env

```bash
cp backend/.env.example backend/.env
```

El archivo `.env` ya viene configurado para Docker:
```bash
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://ollama:11434  # Nombre del servicio Docker
OLLAMA_MODEL=llama3
```

### 2. Iniciar servicios

```bash
docker-compose up -d
```

### 3. Descargar modelo llama3

```bash
# Entrar al contenedor de Ollama
docker exec -it autocompletecv-ollama bash

# Descargar llama3
ollama pull llama3

# Salir
exit
```

### 4. Verificar que todo funciona

```bash
# Ver logs
docker-compose logs -f

# Verificar servicios
docker-compose ps
```

---

## 🧪 Probar el Sistema

### 1. Verificar Backend

```bash
curl http://localhost:8000/health
# Debería responder: {"status":"healthy"}
```

### 2. Verificar LLM

```bash
curl http://localhost:8000/api/v1/llm-info
# Debería mostrar: {"provider":"ollama","model":"llama3","status":"configured"}
```

### 3. Abrir Frontend

Abre tu navegador en: **http://localhost:5173**

Deberías ver la interfaz de chat de autocompletecv.

---

## 📝 Comandos Útiles

### Ver logs de todos los servicios
```bash
docker-compose logs -f
```

### Ver logs de un servicio específico
```bash
docker-compose logs -f backend
docker-compose logs -f ollama
docker-compose logs -f frontend
```

### Reiniciar un servicio
```bash
docker-compose restart backend
```

### Detener todo
```bash
docker-compose down
```

### Detener y eliminar volúmenes (limpieza completa)
```bash
docker-compose down -v
```

### Ver estado de servicios
```bash
docker-compose ps
```

### Entrar a un contenedor (debugging)
```bash
# Backend
docker exec -it autocompletecv-backend bash

# Ollama
docker exec -it autocompletecv-ollama bash

# PostgreSQL
docker exec -it autocompletecv-db psql -U user -d autocompletecv
```

---

## 🔍 Troubleshooting

### El script start.sh no corre

```bash
# Dar permisos de ejecución
chmod +x start.sh
```

### Ollama no responde

```bash
# Ver logs de Ollama
docker-compose logs ollama

# Verificar que el contenedor esté corriendo
docker ps | grep ollama

# Reiniciar Ollama
docker-compose restart ollama
```

### Backend no puede conectar a Ollama

Verifica en los logs del backend:
```bash
docker-compose logs backend
```

Debería mostrar la URL: `http://ollama:11434`

Si hay error de conexión:
```bash
# Verificar que Ollama esté saludable
docker exec autocompletecv-ollama curl http://localhost:11434/api/tags
```

### Frontend no carga

```bash
# Verificar logs
docker-compose logs frontend

# Verificar que el puerto 5173 esté libre
lsof -i :5173
```

### "No space left on device"

Docker se quedó sin espacio:
```bash
# Limpiar imágenes y contenedores no usados
docker system prune -a

# Ver uso de espacio
docker system df
```

### Modelo llama3 muy lento

Opciones:
1. **Usar un modelo más pequeño:**
   ```bash
   # Editar backend/.env
   OLLAMA_MODEL=llama3:8b-instruct-q4_0  # Versión cuantizada
   ```

2. **Cambiar a Groq (cloud, gratis, rápido):**
   ```bash
   # Editar backend/.env
   LLM_PROVIDER=groq
   GROQ_API_KEY=tu_api_key
   ```

---

## 🎯 URLs Importantes

| Servicio | URL | Descripción |
|----------|-----|-------------|
| **Frontend** | http://localhost:5173 | Interfaz de usuario |
| **Backend API** | http://localhost:8000 | API REST |
| **API Docs** | http://localhost:8000/docs | Swagger/OpenAPI |
| **LLM Info** | http://localhost:8000/api/v1/llm-info | Info del proveedor |
| **Ollama API** | http://localhost:11434 | API de Ollama |

---

## 💾 Persistencia de Datos

Los datos se guardan en **volúmenes Docker**:

- `ollama_data`: Modelos de Ollama (llama3, etc.)
- `postgres_data`: Base de datos

Para hacer backup:
```bash
# Listar volúmenes
docker volume ls

# Hacer backup de PostgreSQL
docker exec autocompletecv-db pg_dump -U user autocompletecv > backup.sql
```

---

## 🚀 Próximos Pasos

Una vez que todo funcione:

1. **Probar el chat:**
   - Abre http://localhost:5173
   - Envía un mensaje de prueba

2. **Ver la documentación de la API:**
   - http://localhost:8000/docs

3. **Desarrollar features:**
   - Los cambios en el código se recargan automáticamente (hot reload habilitado)

4. **Cuando quieras deployar:**
   - Cambia a Groq u OpenAI en `.env`
   - Ajusta `docker-compose.yml` para producción

---

## 📊 Uso de Recursos

**Consumo típico:**
- **RAM**: ~4-6 GB (con llama3)
- **CPU**: 10-30% en idle, 100% durante inferencia
- **Disco**: ~7 GB total

**Optimización:**
- Usar modelos más pequeños (llama3:8b)
- Cuantización (q4_0, q5_0)
- GPU si está disponible (descomentar en docker-compose.yml)

---

¿Todo funcionando? **¡Genial!** 🎉

Ahora puedes empezar a desarrollar tu asistente AI de navegación.
