🤖 Telegram Auto-Responder Bot (Python)

Bot para Telegram que responde automáticamente a los mensajes que recibe.
Perfecto para automatizar soporte, respuestas rápidas, atención de usuarios o proyectos de bots personalizados.

🚀 Funcionalidades

✅ Responde automáticamente a los mensajes que envían los usuarios
✅ Configuración sencilla mediante archivo config.json
✅ Código limpio y organizado por módulos
✅ No expone el token gracias a .gitignore
✅ Compatible con cualquier OS (Windows / Mac / Linux)

📁 Estructura del proyecto
telegram-bot-respuestas/
│── bot.py
│── config.json        # No se sube al repo (contiene el token privado)
│── .gitignore
└── README.md

🔧 ¿Cómo instalar y ejecutar?
1️⃣ Clonar el repositorio
git clone https://github.com/Danlk78/telegram-auto-responder-bot.git
cd telegram-auto-responder-bot

2️⃣ Crear y activar entorno virtual
python -m venv venv1


Windows:

venv\Scripts\activate


Linux / MacOS:

source venv/bin/activate

3️⃣ Instalar dependencias
pip install pyTelegramBotAPI

4️⃣ Crear archivo config.json

En la raíz del proyecto, crear un archivo:

config.json

Y pegar:

{
  "telegram_token": "AQUI_TU_TOKEN_DEL_BOT"
}


⚠️ Nunca subas este archivo a GitHub.
Ya está incluido en .gitignore para proteger tu token.

5️⃣ Ejecutar el bot
python bot.py

🧠 Personalización

En bot.py puedes modificar lo que el bot responde:

@bot.message_handler(func=lambda message: True)
def responder(message):
    bot.reply_to(message, "¡Hola! Gracias por escribir 😄")


Cambia el texto para personalizar la respuesta.

📌 Requisitos

Python 3.8+

Cuenta en Telegram

Token del bot desde BotFather

🛡️ Licencia

Este proyecto está bajo licencia MIT, puedes usarlo y modificarlo libremente.

✉️ Contacto / Contratación

Si deseas un bot personalizado para tu negocio:

🔹 Programación en Python
🔹 Integración con APIs
🔹 Bots de soporte automatizado

💬 Contacto por Email:
➡️ (gbraith21@gmail.com)