Toki McBot

Bot para Craftsman 0.15.10/MCPE escrito en Python 3, con soporte para varios bots, farms automáticos, PvP, modo Farm Money, idiomas y equipamiento automático.

Creado por Toki | "@Toki-2626" (https://www.youtube.com/@Toki-2626) en YouTube

Proyecto gratuito y de código abierto. Si pagaste por este script, te estafaron.

---

✨ Correcciones / Fixes

- ✅ Bots V2: funcionamiento corregido.
- ♻️ Respawn automático: los bots vuelven a aparecer después de morir. (Invisibles)
- 🔐 Captchas modernos: añadido soporte para sistemas de verificación más recientes. (Fácil de parchear recomiendo mejorarlo).
- 🆔 Firmas independientes: los bots ya no utilizan todos la misma firma.
- 🛠️ Syntax Errors: errores de sintaxis corregidos.

📋 Requisitos

Solo necesitas Python 3 y su librería estándar. No requiere "pip" ni paquetes externos.

---

📝 README creado por Toki y mejorado y decorado por ChatGPT.

---

🚀 Instalación y ejecución

Repositorio oficial:
https://github.com/tokito012025-hue/McBot015.git

📱 Termux (Android)

Si ya tienes una copia anterior y quieres reemplazarla, primero puedes eliminarla:

rm -rf McBot015

Atención: este comando elimina la carpeta anterior y todo su contenido.

Después, instala y ejecuta el proyecto:

pkg update -y && pkg upgrade -y
pkg install -y git python
git clone https://github.com/tokito012025-hue/McBot015.git
cd McBot015
python3 mcbot.py

🐧 Debian / Linux

sudo apt update
sudo apt install -y git python3
git clone https://github.com/tokito012025-hue/McBot015.git
cd McBot015
python3 mcbot.py

Al iniciar se muestra el menú. Para terminar el programa utiliza CTRL+C.

🎮 Modos disponibles

1. Bots normales: se conectan, se autentican y envían el mensaje configurado.
2. Bots V2: movimiento automático, skins, menú de administración y control de bots.
3. Bots Farm: talan árboles, recogen madera, craftean, pican piedra y entregan materiales.
4. Bots PvP: panel de aproximadores y usuarios específicos, protección del dueño y combate.
5. Money: pide comando, usuario y cantidad; cada bot se autentica y envía una sola vez "/(comando) (usuario) (cantidad)".

⚙️ Funciones añadidas

- Auto-equipamiento: los bots equipan automáticamente la mejor armadura y arma disponible en todos los modos.
- Protección del dueño: en PvP el dueño configurado nunca recibe daño de los bots.
- Idioma recordado: el idioma elegido se guarda en "mcbot_config.json" y no se vuelve a preguntar.
- Nombres Random: si escribes "Random" como nombre base se generan nombres únicos de 6 caracteres alfanuméricos, sin "#", "@" ni caracteres especiales.
- Anti-bloqueo Kyoto-API: limitador de red compartido, conexión escalonada, reenvíos por lote y espaciado de mensajes.
- 5 idiomas: español, English, português, Deutsch y français.

📁 Archivos del proyecto

Toki McBot/
├── mcbot.py          # Script principal del bot
├── Capcha.py         # Detección/resolución de códigos de verificación
├── Creditos.txt      # Tabla de créditos del proyecto
├── LICENSE           # Licencia GNU GPL v3.0
├── README.md         # Este archivo
└── skins/            # Skins PNG personalizables

Archivos generados automáticamente

Al ejecutarse se crean automáticamente:

mcbot_config.json       # Configuración recordada (incluye idioma y modo)
mcbot_known.json        # Nombres ya vistos por servidor
telemetria_bots.jsonl   # Registro local de telemetría

Estos archivos locales no es necesario subirlos a repositorios públicos.

🎨 Skins

Puedes añadir o editar skins en la carpeta "skins/" (PNG de 64x32 o 128x64). La comunidad puede modificarlas y compartirlas libremente.

👤 Créditos

Consulta la tabla completa en "Creditos.txt" (Creditos.txt).

Crédito principal y autoría original: Toki | "@Toki-2626" (https://www.youtube.com/@Toki-2626) en YouTube.

📜 Licencia

Este proyecto se distribuye bajo la GNU General Public License v3.0 (GPL-3.0-only).

La licencia proviene de: https://www.gnu.org/licenses/gpl-3.0.html
