import discord #importa el modulo discord
from discord.ext import commands #importa el modulo commands de discord.ext
import pyttsx3 # importa el modulo pyttsx3 para la sintesis de voz
from datetime import datetime # importa el modulo datetime para manejar fechas y horas
import os # importa el modulo os para manejar archivos y rutas
from bs4 import BeautifulSoup # importa el modulo BeautifulSoup para analizar documentos HTML y XML
import requests # request hace solicitudes HTTP
#confuguracion del bot he intents
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
#======================================================

# Archivo donde se guardan las sugerencias
ARCHIVO_SUGERENCIAS = "sugerencias.txt"
#======================================================

#LINK PARA VER SITIOS WEB
link = "https://www.xataka.com/tag/ciencia-y-tecnologia"
#======================================================

# INICIALISAR EL MOTOR DE VOZ
def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)       # Indica al motor qué texto debe decir
    engine.runAndWait()    # Ejecuta la reproducción de voz
    engine.stop()        # Detiene el motor de voz y elimina los residuos de anteriores usos 
bot.habla = True
#======================================================

#evento que habisa si el bot se conecto
@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}') # Muestra en el chat que el bot con su nombre se conecto
#======================================================

#AYUDA
@bot.command()
async def ayuda(ctx):
    ayuda_text = (
        "Aquí tienes una lista de comandos disponibles:\n"
        "`$hola` - El bot te saluda.\n"
        "`$sugerencia <tu sugerencia>` - Envía una sugerencia para mejorar el bot o el servidor.\n"
        "`$on_of` - Activa o desactiva la función de habla del bot.\n"
        "`$sitio <término de búsqueda>` - Busca artículos relacionados en Xataka Ciencia y Tecnología.\n"
    )
    await ctx.send(ayuda_text)
    if bot.habla == True:
        speak("Aquí tienes una lista de comandos disponibles. Hola, sugerencia, on off, sitio.")

# comando para activar y desactivar la funcion de habla del bot
@bot.command()
async def on_of(ctx):
    if bot.habla == True: # si la variable es verdadera la cambia a falsa
        bot.habla = False
        return await ctx.send('El bot ya no hablara')#el bot deja de hablar
    
    else:
        bot.habla = True
        return await ctx.sent('el bot ahora hablara')
        speak('el bot ahora hablara') #ahora el bot habla
#======================================================

# ESTE COMANDO SALUDA AL USUARIO
@bot.command()
async def hola(ctx):
    return await ctx.send('hola soy meg, un bot de discord, escribe ayuda para ver que comandos tengo')# saluda al usuario
    if bot.habla == True: 
        speak('hola, soy un bot de discord, escribe ayuda para ver que comandos tengo')
#======================================================

# COMANDO PARA RECIBIR SUGERENCIAS DE LOS USUARIOS
@bot.command(name="sugerencia")
async def sugerencia(ctx, *, texto: str = None):
    if texto is None: # Verifica si el usuario proporcionó una sugerencia
        await ctx.send("❗ Debes escribir una sugerencia.\nEjemplo: `!sugerencia Me gustaría un canal de memes`")
        return

    # Crear archivo si no existe
    if not os.path.exists(ARCHIVO_SUGERENCIAS):
        open(ARCHIVO_SUGERENCIAS, "w").close()

    # Formato claro de guardado
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #junta la fecha y hora

    sugerencia_formateada = (
        f"[{timestamp}] | Usuario: {ctx.author} (ID: {ctx.author.id})\n"
        f"Sugerencia: {texto}\n"
        f"{'-'*50}\n"
    )

    # Guardar en archivo
    with open(ARCHIVO_SUGERENCIAS, "a", encoding="utf-8") as f:
        f.write(sugerencia_formateada)

    await ctx.send("📩 **Tu sugerencia ha sido registrada!** Gracias por aportar al servidor.") # le habisa al usuario si su sugerencia fue mandada
#======================================================

@bot.command()
async def sitio(ctx, *, texto):
    response = requests.get(link)
    print(response)
    bs = BeautifulSoup(response.text, 'lxml')
    
    resultados = [] #esta lista guarda almacena todos los articulos encontrados
    for articulo in bs.find_all("h2"):
        titulo = articulo.get_text(strip=True)
        enlace = articulo.find("a")["href"] if articulo.find("a") else None
        if texto.lower() in titulo.lower():
            resultados.append(f"{titulo} → {enlace}")
    if resultados:
        await ctx.send("🔎 Resultados encontrados:\n" + "\n".join(resultados[:5]))
    else:
        await ctx.send(f"No encontré nada sobre **{texto}** en el sitio.")




bot.run('token')# el bot se conecta al servidor con el token

