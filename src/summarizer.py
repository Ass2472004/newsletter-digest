import anthropic

client = anthropic.Anthropic()


def summarize_newsletters(newsletters: list[dict], title: str) -> str:
    if not newsletters:
        return "<p>No se encontraron newsletters en el período indicado.</p>"

    newsletter_text = ""
    for i, n in enumerate(newsletters, 1):
        newsletter_text += f"\n\n--- Newsletter {i} ---\nDe: {n['from']}\nAsunto: {n['subject']}\nFecha: {n['date']}\nContenido:\n{n['body']}"

    prompt = f"""Eres un editor de newsletters. A continuación tienes {len(newsletters)} newsletters que recibí esta semana.

Tu tarea es crear UN digest resumido en español con lo más importante de todas ellas. El digest debe:
- Tener una introducción breve (2-3 líneas)
- Organizar el contenido por temas o por newsletter según lo que tenga más sentido
- Para cada newsletter: un título claro, 2-4 puntos clave en bullets, y una frase de contexto si es necesario
- Terminar con una conclusión de 1-2 líneas con los temas más relevantes de la semana
- Usar formato HTML semántico: usa <h2>, <h3>, <ul>, <li>, <p>, <strong> — sin CSS inline
- Ser conciso pero sustancioso: que valga la pena leerlo

Newsletters recibidas:
{newsletter_text}

Genera el HTML del cuerpo del digest (sin <html>, <head> ni <body>, solo el contenido interno)."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system="Eres un editor de newsletters experto en síntesis y claridad.",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text
