import anthropic
from datetime import datetime

client = anthropic.Anthropic()

SYSTEM_PROMPT = """Eres un asistente experto en filtrado, investigación y síntesis de información. \
Tu especialidad es convertir colecciones de newsletters en briefings ejecutivos concisos, precisos y \
accionables. Escribes siempre en español, en párrafos fluidos y bien redactados, sin bullet points, \
listas ni numeraciones. Tu tono es directo, analítico y eficiente. Eliminas relleno narrativo, \
publicidad, llamadas a la acción irrelevantes y repeticiones. Cada resumen que produces puede \
leerse en menos de 2 minutos."""


def summarize_newsletters(
    newsletters: list[dict],
    title: str,
    geopolitical_context: str = "",
) -> str:
    if not newsletters:
        return "<p>No se encontraron newsletters en el período indicado.</p>"

    today = datetime.now().strftime("%d de %B de %Y")

    newsletter_text = ""
    for i, n in enumerate(newsletters, 1):
        newsletter_text += (
            f"\n\n--- Newsletter {i} ---\n"
            f"De: {n['from']}\n"
            f"Asunto: {n['subject']}\n"
            f"Fecha: {n['date']}\n"
            f"Contenido:\n{n['body']}"
        )

    geo_section = ""
    if geopolitical_context:
        geo_section = f"""
<CONTEXTO_GEOPOLITICO_DEL_DIA>
{geopolitical_context}
</CONTEXTO_GEOPOLITICO_DEL_DIA>
"""

    prompt = f"""Hoy es {today}. A continuación tienes {len(newsletters)} newsletters recibidas y \
contexto geopolítico actualizado del día.

{geo_section}
<NEWSLETTERS>
{newsletter_text}
</NEWSLETTERS>

Tu tarea tiene tres pasos internos que no debes mostrar al usuario:

PASO 1 — FILTRADO: Evalúa cada newsletter. Descarta las que sean puramente promocionales, spam o \
contenido repetitivo sin valor informativo. Conserva solo las que aporten información accionable, \
noticias relevantes o tendencias/insights útiles.

PASO 2 — EXTRACCIÓN: De las newsletters que conservas, extrae:
- Información accionable (algo que el lector puede hacer o aplicar)
- Noticias relevantes (hechos importantes del sector, mercados, tecnología, negocios, etc.)
- Tendencias o insights útiles (patrones, análisis, perspectivas originales)
Si encuentras contenido de Spicy4Tuna o Pedro Buerbaum, integra sus ideas principales y enfoques \
más relevantes de forma destacada pero fluida dentro del resumen.

PASO 3 — SÍNTESIS: Combina todo —incluyendo la situación geopolítica del día— en un único resumen \
coherente. Estructura el texto así:
1. Un párrafo inicial (2-3 frases) que sitúe el contexto del día, integrando lo más relevante de \
la coyuntura geopolítica actual.
2. Párrafos temáticos que desarrollen las ideas principales de las newsletters (sin separar por \
fuente de origen, agrupa por tema). Cada párrafo debe tener sentido por sí solo.
3. Un párrafo de cierre (1-2 frases) que destaque la idea más accionable o el insight más \
relevante del día.

REGLAS DE FORMATO:
- Usa formato HTML semántico: <h2>, <h3>, <p>, <strong> — sin CSS inline, sin <ul>, sin <li>, \
sin <ol>
- No uses bullet points, listas ni numeraciones bajo ningún concepto
- No incluyas introducciones del tipo "A continuación el resumen..." ni metarreferencias al proceso
- No menciones nombres de newsletters a menos que sea relevante para el contexto
- El resultado debe poder leerse en menos de 2 minutos

Genera ahora el HTML del cuerpo del digest (sin <html>, <head> ni <body>)."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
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
