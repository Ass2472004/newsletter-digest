import re
from datetime import datetime

texto = """Geopolítica y seguridad global

El intento de asesinato de Donald Trump durante la cena anual de corresponsales de la Casa Blanca el pasado sábado continúa siendo el epicentro informativo. Un hombre armado fue detenido tras irrumpir en el evento; Trump y la primera dama salieron ilesos. A pesar de la tensión, el Rey Carlos III y la Reina aterrizaron en Washington según lo previsto para una visita de estado de enorme carga simbólica: el objetivo diplomático es suavizar las fricciones entre Londres y Washington en torno a Irán, mientras la oposición israelí se une contra Netanyahu, añadiendo otra capa de complejidad al escenario de Oriente Medio. Trump calificó al Rey de "valiente" por mantener la visita.

En Irán, el tablero se complica: Teherán ha propuesto un plan de paz en tres etapas presentado a Omán y Rusia como mediadores, mientras EE.UU. bloquea el acceso a puertos iraníes. En respuesta, Irán ha impuesto restricciones en el Estrecho de Ormuz, por donde circula aproximadamente el 20% del suministro mundial de petróleo y gas licuado, lo que convierte esta tensión en un riesgo directo para los mercados energéticos globales. El canciller alemán Friedrich Merz advirtió que EE.UU. está siendo "humillado" por Irán, mientras la UE rechaza aliviar sanciones. En Colombia, un atentado con bomba atribuido al Estado Mayor Central dejó al menos 14 muertos y 38 heridos. El gasto militar mundial alcanzó los 2,887 billones de dólares en 2025, el undécimo aumento anual consecutivo, reflejo de un mundo en rearme estructural.

Inteligencia artificial: infraestructura y disrupción económica

Google y Anthropic confirmaron una inversión conjunta de hasta 40.000 millones de dólares que incluye 5 gigavatios de capacidad en Google Cloud y hasta un millón de chips TPU dedicados a entrenar a Claude. Esta operación consolida a Google como el gran proveedor de infraestructura de IA a escala global, papel que también se materializó con Meta, que firmó un acuerdo por más de 10.000 millones de dólares a seis años para alquilar TPU. El AI Index Report 2026 alerta de un desajuste estructural creciente: la tecnología avanza más rápido que la regulación, el talento disponible y los sistemas de evaluación, entrando en una etapa de impacto sistémico sin precedentes. Anthropic lanzó Claude Design, una herramienta que permite crear prototipos, presentaciones y sitios web desde lenguaje natural, compitiendo frontalmente con Figma y Adobe. La ola de despidos vinculada a la IA continúa: Meta eliminó 8.000 puestos —el 10% de su plantilla—, sumándose Amazon, Oracle y Microsoft en una tendencia que ya define el mercado laboral de 2026. China vetó la adquisición de la plataforma de IA Manus por parte de Meta por 2.000 millones de dólares, abriendo una nueva línea de tensión tecnológica entre potencias.

Tim Cook: el líder silencioso que multiplicó Apple por 11

Tras 15 años al frente de Apple, Tim Cook anunció su salida como CEO para el 1 de septiembre de 2026. El balance de su mandato es extraordinario: Apple pasó de facturar 108.000 millones de dólares al año a 144.000 millones en un solo trimestre, y su valoración de mercado escaló de 320.000 millones a 3,7 billones, un multiplicador de casi x11. Su mayor legado silencioso fue la transformación del área de servicios —Apple Music, TV+, Fitness+, almacenamiento en la nube— en la segunda fuente de ingresos de la compañía, una firma que lleva solo su nombre. Cook se va en su mejor momento: con el MacBook Neo ya lanzado, el iPhone Ultra (primer iPhone plegable) en el horizonte y su sucesor John Ternus preparado. Como señala Spicy4Tuna: se hizo un Toni Kroos, salir en la cima sin que nadie te lo pida. Continuará como presidente del consejo, donde su habilidad diplomática —clave para mantener el acceso de Apple al mercado chino— seguirá siendo un activo estratégico para la compañía.

IA y música: primera canción número 1 hecha por inteligencia artificial

En el plano cultural, "Celebrate me", una canción íntegramente generada por IA, alcanzó el número 1 mundial en iTunes. Un hito que abre el debate sobre autoría y rentabilidad: los ingresos estimados de "Blinding Lights" de The Weeknd —la canción más reproducida de la historia de Spotify con 5.240 millones de streams— oscilan entre 15 y 20 millones de dólares solo en esa plataforma. La pregunta que queda en el aire: ¿quién cobra los royalties cuando el autor es una IA?

Salud: el estrés que ves en el espejo

Un dato accionable de NorthPlanner: las canas prematuras no son solo genética. El estrés crónico eleva el cortisol, que a su vez aumenta el peróxido de hidrógeno en el cuero cabelludo, decolorando el pelo desde la raíz. El único momento en que el cuerpo puede revertir este proceso de estrés oxidativo es durante el sueño profundo. Vaciar la mente antes de dormir —escribir, planificar, soltar preocupaciones— no es un hábito opcional sino una necesidad biológica con efectos visibles en el espejo."""

hoy = datetime.now().strftime('%A, %d de %B de %Y').capitalize()
parrafos = [p.strip() for p in texto.strip().split('\n\n') if p.strip()]
bloques = ''
for p in parrafos:
    lineas = p.split('\n')
    if len(lineas) == 1 and len(p) < 80 and not p.endswith('.'):
        bloques += f'<h2 style="color:#1a1a2e;font-size:15px;font-weight:700;margin:24px 0 8px;padding-bottom:5px;border-bottom:2px solid #e8e8f0">{p}</h2>'
    else:
        c = ' '.join(lineas)
        c = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', c)
        bloques += f'<p style="color:#2d2d3a;font-size:15px;line-height:1.75;margin:0 0 16px">{c}</p>'

html = f'''<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body style="margin:0;padding:0;background:#f0f0f5;font-family:Segoe UI,Helvetica,Arial,sans-serif"><table width="100%" cellpadding="0" cellspacing="0" style="background:#f0f0f5;padding:32px 0"><tr><td align="center"><table width="620" cellpadding="0" cellspacing="0"><tr><td style="background:linear-gradient(135deg,#1a1a2e,#0f3460);border-radius:14px 14px 0 0;padding:32px 40px"><p style="color:#f6c90e;font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin:0 0 8px">BRIEFING EJECUTIVO</p><h1 style="color:#fff;font-size:24px;font-weight:700;margin:0 0 6px">Resumen diario</h1><p style="color:#94a3b8;font-size:13px;margin:0">{hoy}</p></td></tr><tr><td style="background:#f6c90e;height:3px"></td></tr><tr><td style="background:#fff;padding:36px 40px">{bloques}</td></tr><tr><td style="background:#1a1a2e;border-radius:0 0 14px 14px;padding:18px 40px"><p style="color:#475569;font-size:11px;margin:0">Generado automáticamente por Claude</p></td></tr></table></td></tr></table></body></html>'''

with open('/tmp/resumen.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('OK')
