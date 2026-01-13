# 🤖 Guía de Uso - autocompletecv

Esta guía te enseña cómo trabajar con **autocompletecv** usando el AIBoilerplate y agentes especializados.

---

## 📚 Tu Proyecto autocompletecv

**autocompletecv** es un asistente AI personal (similar a Comet de Perplexity) que puede:
- Navegar páginas web inteligentemente
- Autocompletar formularios con tus datos
- Extraer información de sitios web
- Preguntarte cuando necesite aclaración

---

## 🎯 Configuración Inicial

### 1. Instalar Dependencias

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install  # Instala navegadores para Playwright
```

**Frontend:**
```bash
cd frontend
npm install
```

### 2. Configurar Variables de Entorno

```bash
# En backend/
cp .env.example .env
# Edita .env y agrega tu OPENAI_API_KEY
```

### 3. Iniciar el Proyecto

**Con Docker (Recomendado):**
```bash
docker-compose up
```

**Manual:**
```bash
# Terminal 1 - Backend
cd backend && source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 2 - Frontend
cd frontend && npm run dev
```

---

## 🎭 Trabajar con Agentes AI

Este proyecto usa el **AIBoilerplate** - todos los agentes AI (Cursor, Claude, Gemini) leen del mismo lugar.

### Agentes Disponibles

| Agente | Archivo | Uso |
|--------|---------|-----|
| **Ultra-Think** (Default) | `.agents/sub-agents/ultra-think.md` | Código, debugging, arquitectura |
| **Project Manager** | `.agents/sub-agents/project-manager.md` | PRDs, tareas, documentación |

---

## 📝 Workflow de Desarrollo

### 1. Crear una Nueva Feature

```
@.agents/sub-agents/project-manager.md
Quiero agregar la funcionalidad de "Detección Automática de Formularios"

La feature debe:
- Detectar campos de formulario en una página
- Identificar qué tipo de dato se necesita
- Sugerir autocompletado con datos del usuario
```

El **project-manager** hará:
1. Te hará preguntas de clarificación
2. Generará un PRD en `.specify/features/form-detection/prd.md`
3. Creará una lista de tareas en `tasks.md`
4. Actualizará `plan.md`

### 2. Implementar Backend

```
@.agents/sub-agents/ultra-think.md
Implementa la task 1.0 del PRD de form-detection
```

### 3. Implementar Frontend

```
@.agents/sub-agents/ultra-think.md
Implementa la UI para mostrar formularios detectados según task 2.0
```

---

## 🏗️ Estructura del Proyecto

```
autocompletecv/
├── AGENTS.md                    # Hub central - léeme primero
├── .specify/
│   ├── memory/
│   │   ├── constitution.md     # Tech stack y reglas
│   │   └── plan.md             # Tareas actuales
│   └── features/              # PRDs de features
├── backend/
│   ├── app/
│   │   ├── agents/            # Agentes LangChain
│   │   ├── browser/           # Automatización Playwright
│   │   ├── api/               # Endpoints FastAPI
│   │   └── main.py
│   └── tests/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   └── App.tsx
│   └── package.json
└── docker-compose.yml
```

---

## 💡 Ejemplos de Uso con Agentes

### Ejemplo 1: Agregar Nuevo Endpoint

```
Crea un endpoint POST /api/v1/analyze-page que reciba una URL
y devuelva los formularios detectados en esa página.

Usa Playwright para cargar la página y LangChain para analizar
los campos del formulario.
```

### Ejemplo 2: Mejorar UI

```
@.agents/sub-agents/ultra-think.md
La interfaz de chat se ve muy básica. Mejórala siguiendo Tailwind:
- Gradientes más modernos
- Animaciones suaves
- Mejor feedback visual
- Theme oscuro/claro
```

### Ejemplo 3: Debugging

```
El browser automation está fallando al detectar campos de email.
Error en browser/form_detector.py línea 45.

Revisa y arregla el selector.
```

---

## 🔧 Comandos Útiles

### Backend
```bash
# Correr tests
pytest

# Ver logs
tail -f logs/app.log

# Crear migración
alembic revision --autogenerate -m "Add sessions table"
```

### Frontend
```bash
# Build para producción
npm run build

# Linting
npm run lint

# Preview build
npm run preview
```

---

## 🎓 Tips para Desarrollo

### 1. Usa el Project Manager para Planning

Siempre empieza features con el project-manager:
```
@.agents/sub-agents/project-manager.md
Nueva feature: [descripción]
```

### 2. Sigue la Constitution

Revisa `.specify/memory/constitution.md` para:
- Naming conventions
- Forbidden patterns
- Security rules

### 3. Actualiza el Plan

Cuando completes tareas, el agente actualizará `plan.md` automáticamente.

### 4. Usa Skills

Los agentes tienen acceso a skills en `.agents/skills/`:
- `create-prd` - Crear documentos de requisitos
- `generate-tasks` - Generar listas de tareas

---

## 🐛 Troubleshooting

### Playwright no encuentra navegador
```bash
playwright install chromium
```

### Error de conexión a DB
```bash
# Verifica que PostgreSQL esté corriendo
docker ps | grep postgres
```

### Frontend no conecta con Backend
Verifica el proxy en `vite.config.ts` y que el backend esté en puerto 8000.

---

## 📖 Próximos Pasos

1. **Lee AGENTS.md** - Es el hub central
2. **Revisa constitution.md** - Conoce las reglas
3. **Crea tu primera feature** - Usa el project-manager
4. **Experimenta** - Prueba diferentes agentes

---

**Recuerda:** Cada archivo `.cursorrules`, `GEMINI.md`, etc. apunta a `AGENTS.md`. Todos los agentes usan las mismas reglas y contexto.

¡Buena suerte! 🚀
