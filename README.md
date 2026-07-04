# 🤖 Agente Inteligente de Promesas de Pago

Sistema automatizado para negociación de acuerdos de pago utilizando LLMs (Ollama) con interfaz gráfica en Gradio.

## 📋 Características

- Negociación conversacional empática usando IA
- Detección automática de fechas de compromiso (DD/MM/AAAA)
- Manejo de situaciones complejas (insultos, reclamos, dudas)
- Análisis de sentimiento al cierre del acuerdo
- Fallback cuando no se llega a un acuerdo
- Interfaz gráfica interactiva con Gradio

## 🛠️ Herramientas (Tools)

| Herramienta | Archivo | Descripción |
|-------------|---------|-------------|
| **Extractor de fecha** | `agent/tools/date_extractor.py` | Extrae fechas en formato DD/MM/AAAA usando regex y normalización |
| **Clasificador de intención** | `agent/tools/intent.py` | Clasifica mensajes en: acuerdo, reclamo, insulto, duda, negociación, despedida |
| **Analizador de sentimiento** | `agent/tools/sentiment.py` | Analiza el tono de la conversación con TextBlob (positivo/negativo/neutral) |
| **Negociador (LLM Prompt)** | `agent/negotiator.py` | Construye el prompt del sistema con reglas de empatía y negociación |
| **Cliente Ollama** | `agent/ollama_client.py` | Wrapper para comunicación con Ollama vía API REST |
| **Manejador de estado** | `agent/state.py` | Almacena historial, datos del cliente y banderas de acuerdo |

## 📐 Diagrama de flujo
[Usuario] → [Gradio Chat] → [Controlador app.py]
↓
¿Primera interacción?
→ Sí: Saludo inicial personalizado
→ No: Construir prompt + historial
↓
Enviar a Ollama (gemma4)
↓
Evaluar respuesta:
┌─ ACUERDO_ALCANZADO → Extraer fecha → Resumen + Sentimiento
├─ NO_ACUERDO → Mensaje de despedida
└─ Otro → Continuar negociación

## ⚙️ Requisitos previos

- **Python** 3.10 o superior
- **Ollama** instalado y corriendo
- Modelo **gemma4:31b-cloud** descargado
- **Git** (para clonar el repositorio)

## 🚀 Instalación y ejecución

1. Clonar el repositorio:
```bash
git clone https://github.com/TU_USUARIO/promise-agent.git
cd promise-agent