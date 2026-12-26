# Mcbot015 — MCBOT PE 0.15.10

**Repositorio:** https://github.com/tokito012025-hue/McBot015

Script Creador Por Toki | [@Toki-2626](https://www.youtube.com/@Toki-2626) en YouTube

> Este script es opensource modificable siempre que dejes los créditos intactos 
>
> **Script Gratis OpenSource** — si pagaste por este script eres idiota

Bot para **Minecraft Pocket Edition 0.15.10** (protocolo 84) pensado para
probarse contra servidores locales o publicos antiguos (PocketMine-MP 2.0.0 )

## Instalación

### Termux (Android)

```bash

pkg update -y && pkg upgrade -y


pkg install -y python git


git clone https://github.com/tokito012025-hue/McBot015.git
cd McBot015


termux-setup-storage


python3 mcbot_pe015.py
```

### Debian (y derivados)

```bash

sudo apt update


sudo apt install -y python3 git


git clone https://github.com/tokito012025-hue/McBot015.git
cd McBot015


python3 mcbot_pe015.py
```

## Uso



```
╔════════════════════════════════════╗
║          MCBOT PE 0.15.10          ║
║             TOKITO                 ║
╚════════════════════════════════════╝
Script Creador Por Toki | @Toki-2626 en youtube
Este script es opensource modificable siempre que dejes los créditos intactos =)
Script Gratis OpenSource
si pagaste por este script eres idiota

Introduce los datos del servidor local.
Deja un campo vacío para usar el valor recordado entre corchetes.

IP del servidor [127.0.0.1]: 
Puerto [19132]: 
Cantidad [1]: 
Nombre de bots [Tokito]: 
Mensajes al unirse (No/mensaje) [No]: 
Veces a decir [1]:            (solo si hay mensaje)
Delay (segundos) [1]:         (solo si hay mensaje)
```


### Parámetros del menú

| Parámetro | Descripción |
|---|---|
| **IP del servidor** |
| **Puerto** | 
| **Cantidad** | Bots a iniciar (1–100). |
| **Nombre de bots** | Base del nombre: si pones `Toki`, cada bot entra como `Toki` + número aleatorio de 4 dígitos ejemplo`Toki7257`), único dentro de la ejecución. |
| **Mensajes al unirse** | `No` = sin mensajes. Un texto = se envía al chat tras entrar (después del registro/login). |
| **Veces a decir** | Cuántas veces dice cada bot el mensaje (mínimo 0). `0` = nunca enviarlo; un número = esa cantidad exacta por bot; `indefinido` = infinitamente hasta CTRL+C. |
| **Delay** | Segundos entre repeticiones (mínimo 0; útil si el servidor tiene anti-spam). El primer mensaje va justo tras el registro/login. |

### Valores recordados

Los últimos valores del menú se guardan en `mcbot_config.json`  Al volver a ejecutar, cada pregunta muestra
el valor recordado entre corchetes: Enter lo reutiliza, escribir otro lo
sustituye. Para borrar el recuerdo, elimina ese archivo.

## Qué hace cada bot

  Permite ingresar cualquier cantidad de  bots que pueden hablar en el chat 
  Capacidad de Registrarse y logearse:
   
   - Nombre nuevo en ese servidor → `/register toki8883`
   - Nombre que ya entró antes en ese servidor → `/login toki8883`
   
   - El historial por servidor se guarda en `mcbot_known.json`
   (`ip:puerto` → nombre → n7mero de spawns confirmados). Si el servidor responde
   que la cuenta ya existe (o que no existe), el bot cambia al otro comando
   una sola vez.

   - Se mantiene conectado 


## Requisitos

- Python 3.8 o superior (solo librería estándar).
- Un servidor PE 0.15.10 compatible (PocketMine-MP 2.0.0).

## Estructura del repositorio

```
Mcbot015/
├── mcbot_pe015.py      # El bot (único archivo necesario)
├── README.md           # Este documento
├── LICENSE             # Licencia GNU GPL v3.0
└── .gitignore          # Ignora config/logs/datos locales
```

## Licencia y créditos

Script creado por Toki | [@Toki-2626](https://www.youtube.com/@Toki-2626)

Este proyecto es gratuito y OpenSource. Puedes usarlo,
modificarlo y distribuirlo respetando la licencia y los
avisos de autoría originales.

Distribuido bajo la licencia GNU GPL v3.0.
