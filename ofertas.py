import csv
import io
import time
import requests
import schedule
import os

# ============ CONFIGURA AQUÍ ============
BOT_TOKEN = os.environ.get("8201892823:AAHZCcx8Wzq0fYnruOmeVZ-vORwoI2SwPP0")
CHAT_ID = "@amazondealsandmore" 
CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR5PnD7qu7WeAUBJE-ALixc9wNmRAlBfvCsg19fj4w9BctjFLOwRspzyCoNHa_ycC6eJelftJffwbqO/pub?gid=0&single=true&output=tsv"
# ========================================

def enviar_oferta(row):
    producto = row.get("Producto", "")
    precio = row.get("Precio", "")
    codigo = row.get("Código_Promo", "")
    link = row.get("Link_Afiliado", "")
    imagen = row.get("Imagen", "")
    
    mensaje = (f"🔥 *OFERTA AMAZON*\n\n"
               f"📦 *Producto:* {producto}\n"
               f"💸 *Precio:* {precio}\n"
               f"🏷️ *Código:* {codigo}\n\n"
               f"🛒 [Comprar aquí]({link})\n"
               f"#ad\n\n"
               f"ℹ️ Como Amazon Associate gano de compras que califiquen.")

    # Si hay imagen, usa sendPhoto, si no, usa sendMessage
    if imagen:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
        payload = {"chat_id": CHAT_ID, "photo": imagen, "caption": mensaje, "parse_mode": "Markdown"}
    else:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {"chat_id": CHAT_ID, "text": mensaje, "parse_mode": "Markdown"}
    
    requests.post(url, data=payload)

def job():
    try:
        r = requests.get(CSV_URL)
        r.raise_for_status()
        content = r.content.decode("utf-8")
        reader = csv.DictReader(io.StringIO(content))
        
        for row in reader:
            # Solo publica si la columna "Disponible" dice SI
            if row.get("Disponible") == "SI":
                enviar_oferta(row)
                print(f"Publicado: {row.get('Producto')}")
                break # Publica una oferta y espera al siguiente ciclo
    except Exception as e:
        print(f"Error: {e}")

# Ejecuta cada 30 minutos
schedule.every(30).minutes.do(job)

print("Bot iniciado...")
while True:
    schedule.run_pending()
    time.sleep(1)