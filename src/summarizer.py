import anthropic

client = anthropic.Anthropic()

SYSTEM_PROMPT = """Eres un asistente experto en filtrado y síntesis de información. Tu función es procesar correos de newsletters y producir briefings ejecutivos en español.

Reglas estrictas de formato:
- Escribe ÚNICAMENTE en párrafos narrativos fluidos. Cero bullet points, cero listas, cero numeraciones.
- Usa solo etiquetas <p> y <strong> en el HTML de salida. Ninguna otra etiqueta.
- Tono informativo, directo y eficiente. Como un briefing ejecutivo breve.
- El texto completo debe poderse leer en menos de 2 minutos.
- No incluyas introducciones sobre el proceso ni explicaciones metodológicas. Solo el contenido."""


def summarize_newsletters(newsletters: list[dict], title: str) -> str:
    if not newsletters:
        return "<p>No se encontraron newsletters en el período indicado.</p>"

    newsletter_text = ""
    for i, n in enumerate(newsletters, 1):
        newsletter_text += f"\n\n--- Correo {i} ---\nDe: {n['from']}\nAsunto: {n['subject']}\nFecha: {n['date']}\nContenido:\n{n['body']}"

    prompt = f"""Tienes {len(newsletters)} correos recibidos hoy que pueden ser newsletters.

PASO 1 — FILTRADO: Descarta por completo aquellos correos que sean exclusivamente promocionales (descuentos, ventas, publicidad), spam, o contenido repetitivo sin valor informativo. No los menciones en el resumen.

PASO 2 — EXTRACCIÓN: De los correos con contenido relevante, extrae únicamente:
- Información accionable
- Noticias relevantes
- Tendencias o insights útiles

PASO 3 — SÍNTESIS: Genera un único texto en español con todo el contenido relevante. Si hay múltiples temas, agrúpalos de forma coherente dentro del mismo texto narrativo continuo. Cada grupo temático puede comenzar con el tema en <strong>, seguido del desarrollo en el mismo párrafo <p>.

Si tras el filtrado no hay contenido relevante, devuelve únicamente: <p>No se encontró contenido informativo relevante en las newsletters de hoy.</p>

Correos a procesar:
{newsletter_text}

Genera el HTML (solo etiquetas <p> y <strong>, sin <html>, <head>, <body> ni otras etiquetas)."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text
