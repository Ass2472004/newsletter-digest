import os
import sys
from datetime import datetime
from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader

from src.gmail_client import get_gmail_service, fetch_newsletters, send_email
from src.summarizer import summarize_newsletters
from src.news_fetcher import fetch_geopolitical_news

load_dotenv()


def main():
    title = os.getenv("NEWSLETTER_TITLE", "Mi Digest Diario")
    days_back = int(os.getenv("DAYS_BACK", "1"))
    sender = os.getenv("SENDER_EMAIL", "")
    recipient = os.getenv("RECIPIENT_EMAIL", "")
    labels = [l.strip() for l in os.getenv("NEWSLETTER_LABELS", "").split(",") if l.strip()]
    senders = [s.strip() for s in os.getenv("NEWSLETTER_SENDERS", "").split(",") if s.strip()]

    print("[1/5] Conectando con Gmail...")
    service = get_gmail_service()

    print(f"[2/5] Buscando newsletters de los últimos {days_back} día(s)...")
    newsletters = fetch_newsletters(service, days_back, labels, senders)
    print(f"      {len(newsletters)} newsletters encontradas.")

    if not newsletters:
        print("No hay newsletters. Abortando.")
        sys.exit(0)

    print("[3/5] Obteniendo contexto geopolítico actualizado...")
    geopolitical_context = fetch_geopolitical_news()
    fetched = "OK" if "No se pudieron" not in geopolitical_context else "sin conexión"
    print(f"      Noticias internacionales: {fetched}.")

    print("[4/5] Generando digest con Claude...")
    digest_html = summarize_newsletters(newsletters, title, geopolitical_context)

    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("newsletter.html")
    full_html = template.render(
        title=title,
        date=datetime.now().strftime("%d de %B de %Y"),
        count=len(newsletters),
        body=digest_html,
    )

    os.makedirs("output", exist_ok=True)
    output_path = f"output/digest_{datetime.now().strftime('%Y%m%d')}.html"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"      Digest guardado en {output_path}")

    print(f"[5/5] Enviando digest a {recipient}...")
    send_email(service, sender, recipient, f"{title} — {datetime.now().strftime('%d/%m/%Y')}", full_html)
    print("      ¡Enviado!")


if __name__ == "__main__":
    main()
