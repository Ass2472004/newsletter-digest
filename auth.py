"""
Ejecuta este script UNA VEZ para autorizar acceso a Gmail.
Necesitas credentials.json descargado de Google Cloud Console.
"""
from src.gmail_client import get_gmail_service

if __name__ == "__main__":
    service = get_gmail_service()
    profile = service.users().getProfile(userId="me").execute()
    print(f"Autenticado como: {profile['emailAddress']}")
    print("token.json generado. Ya puedes ejecutar main.py.")
