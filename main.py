import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Cargar variables de entorno desde .env
load_dotenv()

# Obtener el token desde las variables de entorno
TOKEN = os.getenv('TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mensaje de bienvenida que pide la edad."""
    mensaje = (
        "¡Hola! Soy tu Mediador Cultural. 🏛️\n"
        "Para personalizar tu experiencia, decime: ¿Cuántos años tenés? (Escribí solo el número)"
    )
    await update.message.reply_text(mensaje)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Procesa la edad y deriva al flujo cultural correspondiente."""
    texto = update.message.text
    
    try:
        edad = int(texto)
        
        # LÓGICA DE SEGMENTACIÓN CULTURAL
        if edad <= 12:
            respuesta = "🎮 ¡Genial! ¿Sabías que en Buenos Aires hay un museo con dinosaurios reales? ¡Vamos a jugar una trivia sobre ellos! ¿Estás listo?"
        
        elif 13 <= edad <= 17:
            respuesta = "📱 ¡Qué onda! Hoy hay una movida de arte urbano en Palermo. ¿Querés que te pase las coordenadas para ir a sacar fotos o preferís un desafío de cultura pop porteña?"
        
        elif 18 <= edad <= 60:
            respuesta = "🍽️ ¡Bienvenido! Hoy es el día de la empanada. Tengo un cupón de 20% de descuento para un bodegón histórico en San Telmo, o si preferís, te paso la receta tradicional para que la hagas en casa. ¿Qué elegís?"
        
        else: # Mayores de 60
            respuesta = "☕ Qué gusto saludarte. Hoy recordábamos cómo eran los cines de barrio antes en la ciudad. ¿Tenés alguna anécdota de tu cine favorito que te gustaría compartir y guardar en nuestra memoria cultural?"
            
        await update.message.reply_text(respuesta)
        
    except ValueError:
        # Si el usuario escribe texto en lugar de un número
        await update.message.reply_text("Por favor, escribí solo el número de tu edad para empezar (ejemplo: 25).")

if __name__ == '__main__':
    print("Iniciando el Mediador Cultural...")
    
    # Construir la aplicación
    app = Application.builder().token(TOKEN).build()
    
    # Manejadores de comandos y mensajes
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot corriendo correctamente. Presioná Ctrl+C en la terminal para detenerlo.")
    app.run_polling()