# 🤖 Multi-Provider LLM Guide - autocompletecv

## Proveedores Soportados

**autocompletecv** soporta **5 proveedores de LLM** diferentes. Puedes cambiar entre ellos fácilmente con una variable de entorno.

---

## 📊 Comparación de Proveedores

| Proveedor | Velocidad | Costo | Calidad | Mejor Para |
|-----------|-----------|-------|---------|------------|
| **Ollama** | Media | Gratis (local) | Buena | Desarrollo, privacidad |
| **Groq** | ⚡ Muy rápida | 💰 Muy barato | Muy buena | Producción rápida |
| **OpenAI** | Rápida | 💰💰 Caro | Excelente | Calidad máxima |
| **Together.ai** | Media | 💰 Barato | Buena | Open source |
| **Anthropic** | Rápida | 💰💰 Caro | Excelente | Contexto largo, Claude |

---

## 🚀 Quick Start

### 1. Configurar Provider

Edita tu archivo `.env`:

```bash
# Cambiar el proveedor (elige uno)
LLM_PROVIDER=ollama     # Local, gratis
# LLM_PROVIDER=groq     # Producción, rápido
# LLM_PROVIDER=openai   # Calidad máxima
# LLM_PROVIDER=together # Open source
# LLM_PROVIDER=anthropic # Claude
```

### 2. Configurar API Keys (si no usas Ollama)

```bash
# Solo necesitas configurar el provider que vayas a usar

# Groq (Recomendado para producción)
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
GROQ_MODEL=llama-3.3-70b-versatile

# OpenAI
OPENAI_API_KEY=sk-xxxxxxxxxxxxx
OPENAI_MODEL=gpt-4o-mini

# Together.ai
TOGETHER_API_KEY=xxxxxxxxxxxxx
TOGETHER_MODEL=meta-llama/Llama-3-70b-chat-hf

# Anthropic (Claude)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
```

---

## 📝 Configuración Detallada

### Ollama (Local - Desarrollo)

**Ventajas:**
- ✅ Gratis
- ✅ Privacidad total (local)
- ✅ Sin límites de uso
- ✅ Funciona sin internet

**Instalación:**
```bash
# macOS/Linux
brew install ollama

# Iniciar servicio
ollama serve

# Descargar modelo
ollama pull llama3
```

**Configuración `.env`:**
```bash
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3
```

**Modelos recomendados:**
- `llama3` - General purpose (8B parámetros)
- `llama3:70b` - Mejor calidad (70B parámetros)
- `codellama` - Especializado en código

---

### Groq (Producción - Rápido)

**Ventajas:**
- ✅ **Extremadamente rápido** (inferencia optimizada)
- ✅ Muy barato
- ✅ Excelente para producción
- ✅ API compatible con OpenAI

**Configuración `.env`:**
```bash
LLM_PROVIDER=groq
GROQ_API_KEY=gsk_your_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

**Obtener API Key:**
1. Ir a https://console.groq.com/
2. Crear cuenta gratis
3. Generar API key

**Modelos recomendados:**
- `llama-3.3-70b-versatile` - Mejor balance (RECOMENDADO)
- `llama-3.1-8b-instant` - Más rápido, menor costo
- `mixtral-8x7b-32768` - Gran contexto

**Pricing:** ~$0.05-0.10 por 1M tokens

---

### OpenAI (Calidad Máxima)

**Ventajas:**
- ✅ Mejor calidad en razonamiento
- ✅ Excelente seguimiento de instrucciones
- ✅ Actualizaciones frecuentes

**Configuración `.env`:**
```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your_key_here
OPENAI_MODEL=gpt-4o-mini
OPENAI_TEMPERATURE=0.0
```

**Obtener API Key:**
1. Ir a https://platform.openai.com/
2. Crear cuenta y agregar crédito
3. Generar API key

**Modelos recomendados:**
- `gpt-4o-mini` - Balance costo/calidad (RECOMENDADO)
- `gpt-4o` - Máxima calidad, más caro
- `gpt-3.5-turbo` - Más barato, menor calidad

**Pricing:**
- `gpt-4o-mini`: ~$0.15/$0.60 por 1M tokens (input/output)
- `gpt-4o`: ~$2.50/$10.00 por 1M tokens

---

### Together.ai (Open Source)

**Ventajas:**
- ✅ Muchos modelos open source
- ✅ Precios competitivos
- ✅ Control sobre el modelo

**Configuración `.env`:**
```bash
LLM_PROVIDER=together
TOGETHER_API_KEY=your_key_here
TOGETHER_MODEL=meta-llama/Llama-3-70b-chat-hf
```

**Obtener API Key:**
1. Ir a https://api.together.xyz/
2. Crear cuenta
3. Generar API key

**Modelos recomendados:**
- `meta-llama/Llama-3-70b-chat-hf` - Mejor calidad
- `mistralai/Mixtral-8x7B-Instruct-v0.1` - Gran contexto
- `meta-llama/Llama-3-8b-chat-hf` - Más económico

---

### Anthropic (Claude)

**Ventajas:**
- ✅ Excelente para contextos largos (200K tokens)
- ✅ Muy preciso siguiendo instrucciones
- ✅ Enfoque en seguridad

**Configuración `.env`:**
```bash
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-your_key_here
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
ANTHROPIC_TEMPERATURE=0.0
```

**Obtener API Key:**
1. Ir a https://console.anthropic.com/
2. Crear cuenta
3. Generar API key

**Modelos recomendados:**
- `claude-3-5-sonnet-20241022` - Mejor balance (RECOMENDADO)
- `claude-3-5-haiku-20241022` - Más rápido/barato
- `claude-3-opus-20240229` - Máxima calidad

---

## 💻 Uso en Código

### Obtener LLM Instance

```python
from app.core.llm_factory import get_llm, get_cached_llm

# Opción 1: Nueva instancia
llm = get_llm()

# Opción 2: Instancia cacheada (recomendado)
llm = get_cached_llm()

# Usar el LLM
response = llm.invoke("¿Cómo estás?")
print(response.content)
```

### Cambiar Provider en Runtime

```python
from app.core.llm_factory import reset_llm_cache
from app.core.config import get_settings

# Cambiar configuración
settings = get_settings()
settings.llm_provider = "groq"

# Resetear cache para usar el nuevo provider
reset_llm_cache()

# Ahora usará Groq
llm = get_cached_llm()
```

### Manejo de Errores

```python
from app.core.llm_factory import get_llm, UnsupportedLLMProviderError

try:
    llm = get_llm()
    response = llm.invoke("Test")
except UnsupportedLLMProviderError as e:
    print(f"Provider no soportado: {e}")
except Exception as e:
    print(f"Error al usar LLM: {e}")
```

---

## 🔄 Cambiar de Provider

Es muy fácil cambiar entre proveedores:

1. **Edita `.env`:**
   ```bash
   LLM_PROVIDER=groq  # Cambiar de ollama a groq
   ```

2. **Reinicia el servidor:**
   ```bash
   # El servidor cargará la nueva configuración
   uvicorn app.main:app --reload
   ```

3. **¡Listo!** Ahora usas Groq en lugar de Ollama

---

## 💡 Recomendaciones

### Para Desarrollo
```bash
LLM_PROVIDER=ollama
```
- Gratis, rápido setup, privacidad

### Para Producción (Budget)
```bash
LLM_PROVIDER=groq
GROQ_MODEL=llama-3.3-70b-versatile
```
- Muy rápido, muy barato, buena calidad

### Para Producción (Calidad)
```bash
LLM_PROVIDER=openai
OPENAI_MODEL=gpt-4o-mini
```
- Excelente calidad, precio razonable

### Para Máxima Calidad
```bash
LLM_PROVIDER=anthropic
ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
```
- Mejor razonamiento, contexto largo

---

## 🐛 Troubleshooting

### Error: "Unsupported LLM provider"
- Verifica que `LLM_PROVIDER` sea uno de: `ollama`, `groq`, `openai`, `together`, `anthropic`

### Error: "Invalid API key"
- Verifica que la API key sea correcta
- Asegúrate de tener créditos (OpenAI, Anthropic)

### Ollama no conecta
```bash
# Verificar que Ollama esté corriendo
curl http://localhost:11434/api/tags

# Si no responde, iniciar servicio
ollama serve
```

### LLM muy lento
- Usa Groq para máxima velocidad
- O modelos más pequeños (8B en lugar de 70B)

---

## 📊 Monitoreo de Costos

Para trackear cuánto gastas:

```python
from app.core.llm_factory import get_cached_llm

llm = get_cached_llm()

# La mayoría de providers tienen callbacks para tracking
# Ver documentación de LangChain para más detalles
```

---

**¡Experimenta con diferentes providers para encontrar el mejor balance para tu caso de uso!** 🚀
