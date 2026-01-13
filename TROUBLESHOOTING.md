# ⚠️ Problemas Comunes y Soluciones

## Error: "cannot replace to directory... /node_modules"

**Síntoma:**
```
=> ERROR [frontend 5/5] COPY . .
cannot replace to directory /var/lib/docker/overlay2/.../app/node_modules/@types/react with file
```

**Causa:**
Docker intenta copiar `node_modules` locales al contenedor, generando conflicto.

**Solución:**
Los archivos `.dockerignore` ya están creados. Si el problema persiste:

```bash
# 1. Limpiar Docker
docker-compose down
docker system prune -f

# 2. Rebuil sin cache
docker-compose build --no-cache

# 3. Iniciar servicios
docker-compose up -d
```

---

## Error: "version is obsolete"

**Mensaje:**
```
WARN: the attribute `version` is obsolete
```

**Solución:**
Este es solo un warning, no afecta la funcionalidad. Puedes ignorarlo o remover la línea `version: '3.8'` del `docker-compose.yml`.

---

## Ollama no descarga el modelo

**Síntoma:**
El contenedor de Ollama está corriendo pero no tiene el modelo llama3.

**Solución:**
```bash
# Descargar modelo manualmente
docker exec -it autocompletecv-ollama ollama pull llama3

# Verificar modelos disponibles
docker exec -it autocompletecv-ollama ollama list
```

---

## Backend no puede conectar a Ollama

**Error en logs:**
```
Connection refused: http://ollama:11434
```

**Solución:**
```bash
# Verificar que Ollama esté corriendo
docker ps | grep ollama

# Verificar health del servicio
docker inspect autocompletecv-ollama | grep Health -A 10

# Reiniciar Ollama
docker-compose restart ollama
```

---

## "Port already in use"

**Error:**
```
Error: bind: address already in use
```

**Solución:**
```bash
# Ver qué proceso usa el puerto (ej: 8000)
lsof -i :8000

# Matar el proceso
kill -9 <PID>

# O cambiar el puerto en docker-compose.yml
```

---

## Frontend tarda mucho en hacer npm install

**Causa:**
Descarga de paquetes en cada build.

**Solución:**
Usar volumen persistente para node_modules (ya configurado en docker-compose.yml):
```yaml
volumes:
  - ./frontend:/app
  - /app/node_modules  # Esto mantiene node_modules en el contenedor
```

---

## Playwright falla al instalar navegadores

**Error:**
```
Failed to install browser
```

**Solución:**
```bash
# Rebuil solo el backend con más memoria
docker-compose build --no-cache backend

# Si persiste, instalar manualmente
docker exec -it autocompletecv-backend playwright install chromium
```

---

## "No space left on device"

**Causa:**
Docker se quedó sin espacio.

**Solución:**
```bash
# Ver uso de espacio
docker system df

# Limpiar todo (⚠️ cuidado: borra imágenes no usadas)
docker system prune -a

# Limpiar volúmenes no usados
docker volume prune
```

---

## Base de datos no persiste datos

**Causa:**
Volumen no configurado correctamente.

**Verificar:**
```bash
# Ver volúmenes
docker volume ls | grep autocompletecv

# Debería mostrar:
# autocompletecv_postgres_data
# autocompletecv_ollama_data
```

---

## Hot reload no funciona

**Síntoma:**
Cambios en código no se reflejan automáticamente.

**Verificar volúmenes en docker-compose.yml:**
```yaml
volumes:
  - ./backend:/app  # Debe estar presente
  - ./frontend:/app # Debe estar presente
```

**Reiniciar servicio:**
```bash
docker-compose restart backend
docker-compose restart frontend
```

---

## Ver logs de errores

```bash
# Todos los servicios
docker-compose logs -f

# Un servicio específico
docker-compose logs -f backend
docker-compose logs -f ollama

# Últimas 100 líneas
docker-compose logs --tail=100 backend
```

---

## Resetear todo completamente

```bash
# Detener y eliminar todo (⚠️ borra datos!)
docker-compose down -v

# Limpiar sistema
docker system prune -a

# Rebuild desde cero
docker-compose build --no-cache

# Iniciar
docker-compose up -d
```

---

## Verificar que todo funciona

```bash
# 1. Ver estado de servicios
docker-compose ps

# 2. Verificar health de servicios
docker ps

# 3. Test de conectividad
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/llm-info
curl http://localhost:11434/api/tags

# 4. Ver logs en tiempo real
docker-compose logs -f
```
