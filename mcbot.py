#!/usr/bin/env python3
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube

import base64
import hashlib
import heapq
import ipaddress
import json
import locale
import math
import os
import random
import re
import secrets
import select
import signal
import socket
import struct
import sys
import threading
import time
import uuid
import zlib

try:
    import Capcha as _capcha
except Exception:
    _capcha = None


MAGIC = b"\x00\xff\xff\x00\xfe\xfe\xfe\xfe\xfd\xfd\xfd\xfd\x12\x34\x56\x78"
RAKNET_PROTOCOL = 6
MC_PROTOCOL = 84

ID_UNCONNECTED_PING = 0x01
ID_UNCONNECTED_PONG = 0x1C
ID_OPEN_CONN_REQ1 = 0x05
ID_OPEN_CONN_REPLY1 = 0x06
ID_OPEN_CONN_REQ2 = 0x07
ID_OPEN_CONN_REPLY2 = 0x08
ID_CLIENT_CONNECT = 0x09
ID_SERVER_HANDSHAKE = 0x10
ID_CLIENT_HANDSHAKE = 0x13
ID_CLIENT_DISCONNECT = 0x15
ID_PING = 0x00
ID_PONG = 0x03
ID_ACK = 0xC0
ID_NACK = 0xA0
FRAME_ID = 0x84

REL_UNRELIABLE = 0
REL_RELIABLE = 2
REL_RELIABLE_ORDERED = 3

PID_LOGIN = 0x01
PID_PLAY_STATUS = 0x02
PID_DISCONNECT = 0x05
PID_BATCH = 0x06
PID_TEXT = 0x07
PID_START_GAME = 0x09
PID_MOVE_PLAYER = 0x10
ALTURA_OJOS = 1.62
ARCO_SALTO = (0.35, 0.70, 1.00, 1.08, 1.05, 1.00)
PID_PLAYER_ACTION = 0x20
PID_RESPAWN = 0x28
ACTION_SPAWN_SAME_DIMENSION = 7
PID_ADD_PLAYER = 0x0A
PID_REMOVE_BLOCK = 0x12
PID_REMOVE_ENTITY = 0x0C
PID_ADD_ITEM_ENTITY = 0x0D
PID_TAKE_ITEM_ENTITY = 0x0E
PID_MOVE_ENTITY = 0x0F
PID_ADD_ENTITY = 0x0B
PID_ADVENTURE_SETTINGS = 0x31
PID_SET_PLAYER_GAMETYPE = 0x37
PID_SET_ENTITY_MOTION = 0x23
PID_UPDATE_BLOCK = 0x13
PID_DROP_ITEM = 0x29
BLOCK_LOG = 17
ACTION_START_BREAK = 0
ACTION_STOP_BREAK = 2
ACTION_START_SPRINT = 9
ACTION_STOP_SPRINT = 10
PID_FULL_CHUNK_DATA = 0x34
PID_CONTAINER_OPEN = 0x2A
PID_CONTAINER_CLOSE = 0x2B
PID_CONTAINER_SET_SLOT = 0x2C
PID_CONTAINER_SET_DATA = 0x2D
PID_CONTAINER_SET_CONTENT = 0x2E
PID_CRAFTING_DATA = 0x2F
PID_CRAFTING_EVENT = 0x30
PID_MOB_EQUIPMENT = 0x1B
PID_ENTITY_EVENT = 0x18
PID_UPDATE_ATTRIBUTES = 0x1A
PID_MOB_ARMOR_EQUIPMENT = 0x1C
PID_INTERACT = 0x1E
PID_USE_ITEM = 0x1F
PID_SET_HEALTH = 0x25
PID_ANIMATE = 0x27
PID_PLAYER_LIST = 0x38
SPECIAL_ARMOR = 0x78
ACTION_INTERACT_ATTACK = 2
ACTION_ANIMATE_SWING = 1
ENTITY_EVENT_HURT = 2
ENTITY_EVENT_DEATH = 3
ENTITY_EVENT_RESPAWN = 17
PVP_RADIO_APROXIMADOR = 14.0
PVP_ALCANCE_ATAQUE = 5.6
PVP_CADENCIA_MIN = 0.55
PVP_CADENCIA_MAX = 0.65
EQUIPO_RADIO_RECOGIDA = 24.0
ITEM_PLANK = 5
ITEM_STICK = 280
ITEM_WORKBENCH = 58
ITEM_WOOD_PICKAXE = 270
ITEM_STONE_PICKAXE = 274
ITEM_COBBLE = 4
HERRAMIENTAS_1 = frozenset((256, 257, 258, 259, 261, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 283, 284, 285, 286, 290, 291, 292, 293, 294, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 346, 359, 416))
BLOCK_STONE = 1
PID_REQUEST_CHUNK_RADIUS = 0x3D
PID_CHUNK_RADIUS_UPDATED = 0x3E

PLAY_STATUS_LOGIN_SUCCESS = 0
PLAY_STATUS_LOGIN_FAILED_CLIENT = 1
PLAY_STATUS_LOGIN_FAILED_SERVER = 2
PLAY_STATUS_PLAYER_SPAWN = 3

TEXT_TYPE_CHAT = 1

MOJANG_PUBKEY = ("MHYwEAYHKoZIzj0CAQYFK4EEACIDYgAE8ELkixyLcwlZryUQcu1TvPOmI2B7vX83ndn"
                 "WRUaXm74wFfa5f/lwQNTfrLVHa2PmenpGI6JhIMUJaWZrjmMj90NoKNFSNBuKdm8rYiXsfaz"
                 "3K36x/1U26HpG0ZxK/V1V")

REGISTER_COMMAND = "/register toki8883"
LOGIN_COMMAND = "/login toki8883"
MAX_BOTS_HARD_LIMIT = 100
WINDOW_SIZE = 2048
MAX_SPLIT_SIZE = 128
CAPTCHA_ESPERA_VERIFICACION = 2.0
CAPTCHA_ESPERA_PROMPT = 0.6
RESPAWN_INTERVALO = 0.9
RESPAWN_MAX_INTENTOS = 3
RESPAWN_GRACIA_SALUD = 0.6

# Script creado por Toki | @Toki-2626 en youtube
_CS_SUELO = 1
_CS_OPACO = 2
_CS_OTRO = 4
_CS_AGUA = 8
_CS_PELIGRO = 16
_CS_PIEDRA = 32
_CS_TIERRA = 64
_CS_TRONCO = 128
_CS_HOJA = 256
_CS_EX_PISO = (0, 17, 18, 31, 32, 37, 38, 6, 8, 9, 81, 10, 11)
_CS_EX_OTRO = (0, 1, 2, 3, 6, 8, 9, 17, 18, 31, 32, 37, 38)
_TABLA_BLOQUES = [0] * 256
for _bid in range(256):
    _f = 0
    if _bid == 18:
        _f = _CS_HOJA
    elif _bid != 0:
        _f |= _CS_SUELO
        if _bid not in _CS_EX_PISO:
            _f |= _CS_OPACO
        if _bid not in _CS_EX_OTRO:
            _f |= _CS_OTRO
        if _bid in (8, 9):
            _f |= _CS_AGUA
        if _bid in (81, 10, 11):
            _f |= _CS_PELIGRO
        if _bid == 1:
            _f |= _CS_PIEDRA
        if _bid in (2, 3):
            _f |= _CS_TIERRA
        if _bid == 17:
            _f |= _CS_TRONCO
    _TABLA_BLOQUES[_bid] = _f


# Script creado por Toki | @Toki-2626 en youtube
class ConjuntoBloques:
    """Conjunto de coordenadas (x, y, z) indexado por columna (x, z) con mascara de bits en y."""
    __slots__ = ("_cols", "_total")

    # Script creado por Toki | @Toki-2626 en youtube
    def __init__(self):
        self._cols = {}
        self._total = 0

    # Script creado por Toki | @Toki-2626 en youtube
    def add(self, pos):
        x, y, z = pos
        if y < 0:
            return
        col = (x, z)
        m = self._cols.get(col, 0)
        bit = 1 << y
        if not (m & bit):
            self._cols[col] = m | bit
            self._total += 1

    # Script creado por Toki | @Toki-2626 en youtube
    def discard(self, pos):
        x, y, z = pos
        if y < 0:
            return
        col = (x, z)
        m = self._cols.get(col)
        if m is None:
            return
        bit = 1 << y
        if m & bit:
            m ^= bit
            self._total -= 1
            if m:
                self._cols[col] = m
            else:
                del self._cols[col]

    # Script creado por Toki | @Toki-2626 en youtube
    def __contains__(self, pos):
        try:
            x, y, z = pos
        except Exception:
            return False
        if y < 0:
            return False
        m = self._cols.get((x, z))
        if m is None:
            return False
        return bool((m >> y) & 1)

    # Script creado por Toki | @Toki-2626 en youtube
    def __len__(self):
        return self._total

    # Script creado por Toki | @Toki-2626 en youtube
    def __iter__(self):
        for (x, z), m in self._cols.items():
            while m:
                lsb = m & -m
                yield (x, lsb.bit_length() - 1, z)
                m ^= lsb

    # Script creado por Toki | @Toki-2626 en youtube
    def descartar_chunk(self, cx, cz):
        cols = self._cols
        total = self._total
        x0 = cx << 4
        z0 = cz << 4
        for x in range(x0, x0 + 16):
            for z in range(z0, z0 + 16):
                m = cols.pop((x, z), 0)
                if m:
                    total -= m.bit_count()
        self._total = total

    # Script creado por Toki | @Toki-2626 en youtube
    def add_columna(self, x, z, mask):
        col = (x, z)
        viejo = self._cols.get(col, 0)
        nuevo = viejo | mask
        if nuevo != viejo:
            self._cols[col] = nuevo
            self._total += mask.bit_count()

    # Script creado por Toki | @Toki-2626 en youtube
    def quitar_columna(self, x, z):
        m = self._cols.pop((x, z), 0)
        if m:
            self._total -= m.bit_count()

    # Script creado por Toki | @Toki-2626 en youtube
    def mascara(self, x, z):
        return self._cols.get((x, z), 0)

    # Script creado por Toki | @Toki-2626 en youtube
    def iter_cercano(self, px, pz, radio):
        if not self._cols:
            return
        cols = self._cols
        px = int(px)
        pz = int(pz)
        for x in range(px - radio, px + radio + 1):
            for z in range(pz - radio, pz + radio + 1):
                m = cols.get((x, z))
                if m:
                    while m:
                        lsb = m & -m
                        yield (x, lsb.bit_length() - 1, z)
                        m ^= lsb

    # Script creado por Toki | @Toki-2626 en youtube
    def max_columna(self, x, z):
        m = self._cols.get((x, z), 0)
        return m.bit_length() - 1 if m else -1

print_lock = threading.Lock()


# Script creado por Toki | @Toki-2626 en youtube
def log_line(msg):
    with print_lock:
        print(msg, flush=True)


COLOR_ENABLED = "NO_COLOR" not in os.environ
_ADMIN_QUIET_ACTIVE = False


# Script creado por Toki | @Toki-2626 en youtube
def col(text, code):
    if not COLOR_ENABLED:
        return text
    return "\033[%sm%s\033[0m" % (code, text)


# Script creado por Toki | @Toki-2626 en youtube
LANGUAGES = {"es": "Español", "en": "English", "pt": "Português", "de": "Deutsch", "fr": "Français"}
_current_lang = "es"
STRINGS = {"es": {
    "lang_detected": "Idioma detectado: {name} ({code})",
    "lang_confirm": "¿Es este tu idioma?",
    "lang_choose_title": "Elige tu idioma:",
    "opt_yes": "Sí.", "opt_no": "No.", "opt_no_other": "No, elegir otro idioma.",
    "invalid_option": "Opción no válida, inténtalo de nuevo.",
    "intro_config": "Introduce los datos del servidor local.",
    "empty_hint": "Deja un campo vacío para usar el valor recordado entre corchetes.",
    "prompt_ip": "IP del servidor", "prompt_port": "Puerto", "prompt_count": "Cantidad",
    "prompt_bot_name": "Nombre de bots", "prompt_message": "Mensajes al unirse (No/mensaje)",
    "prompt_times": "Veces a decir", "prompt_delay": "Delay (segundos)",
    "invalid_ip": "Valor no válido: escribe una IPv4 o un hostname resoluble.",
    "invalid_port": "Puerto no válido: debe estar entre 1 y 65535.",
    "invalid_count": "Cantidad no válida: número positivo (máximo seguro {max}).",
    "invalid_name": "Nombre no válido: usa letras, números o _ (máx. 11).",
    "invalid_message_long": "Mensaje demasiado largo (máx. 500 caracteres).",
    "invalid_times": "Veces no válido: escribe un número >= 0 (0 = no enviar) o 'indefinido'.",
    "invalid_delay": "Delay no válido: escribe 0 o más segundos (p. ej. 0.5, 2, 5).",
    "mode_title": "Selecciona el modo", "mode_normal": "Bots normales", "mode_v2": "Bots V2",
    "mode_chosen_normal": "Modo normal seleccionado. Se conserva tu configuración.",
    "v2_warn_title": "¡ADVERTENCIA!",
    "v2_warn_body": "Son demasiados bots para controlar realmente con el sistema V2.",
    "v2_warn_question": "¿Realmente deseas continuar?",
    "skin_ask": "¿Deseas seleccionar una skin específica indicando su ruta?",
    "skin_opt_yes": "Sí: introducir ruta de la skin.", "skin_opt_no": "No: utilizar skins aleatorias.",
    "skin_path_prompt": "Ruta de la skin", "skin_not_found": "No existe el archivo: {path}",
    "skin_invalid": "Skin no válida: {err}",
    "skin_err_dims": "Dimensiones no válidas: {w}x{h} (se espera 64x32, o 128x64 clásico)",
    "skin_err_modern": "Formato 128x128 no compatible con PE 0.15.10 (usa una skin clásica 64x32)",
    "skin_err_interlace": "PNG entrelazado (interlace) no soportado",
    "skin_err_big": "Imagen demasiado grande ({w}x{h})",
    "skin_err_decode": "No se pudo leer el PNG: {err}",
    "skin_folder_skip": "Skin de carpeta omitida ({file}): {err}",
    "skin_log": "Skin: {name} ({source})",
    "move_ask": "¿Qué comportamiento deseas utilizar?",
    "move_opt_wander": "Caminar aleatoriamente.", "move_opt_near": "Caminar cerca de su posición.",
    "move_opt_still": "Permanecer quietos.", "move_opt_goto": "Ir a un destino.", "move_opt_paused": "Empezar pausado.", "move_goto_prompt": "Destino (x,z o nombre de jugador)",
    "move_mode_wander": "caminar aleatoriamente", "move_mode_near": "caminar cerca", "move_mode_still": "quieto", "move_mode_goto": "ir a un destino", "move_mode_paused": "pausado",
    "sum_server": "Servidor", "sum_port": "Puerto", "sum_bots": "Bots", "sum_bot_name": "Nombre de bots",
    "sum_mode": "Modo", "sum_skin": "Skin", "sum_movement": "Movimiento",
    "sum_messages": "Mensajes", "sum_times": "Veces a decir", "sum_delay": "Delay",
    "sum_no_messages": "No", "sum_no_messages_suffix": "— (sin mensajes)",
    "sum_times_infinite": "indefinido (infinitamente)",
    "sum_skin_route": "ruta: {path}", "sum_skin_random": "aleatorias (cada bot una distinta)",
    "starting": "Iniciando...", "ctrlc_received": "CTRL+C recibido: deteniendo bots ordenadamente...",
    "stopped_ctrlc": "Detenido con CTRL+C.", "stopped_all": "Todos los bots han terminado.",
    "status_title": "========== MCBOT STATUS ==========",
    "status_configured": "Bots configurados", "status_active": "Bots activos",
    "status_connected": "Bots conectados", "status_disconnected": "Bots desconectados",
    "status_running": "EJECUTÁNDOSE", "status_press": "Presiona CTRL + C para detener.",
    "final_title": "========== MCBOT STATUS (FINAL) ==========",
    "admin_title": "MENÚ DE ADMINISTRACIÓN — BOTS V2",
    "admin_speak": "Hablar", "admin_commands": "Ejecutar comandos", "admin_move": "Movimiento",
    "admin_skins": "Skins", "admin_manage": "Administrar bots", "admin_status": "Estado",
    "admin_back": "Volver", "admin_watch": "Vigilancia en vivo (Enter vuelve al menú)", "admin_exit": "Salir", "admin_farm": "FARM — activar, modos y estado", "farm_activate": "Activar FARM", "farm_deactivate": "Desactivar FARM", "farm_auto": "Modo AUTOMÁTICO", "farm_partial": "Modo AUTOMÁTICO PARCIAL", "farm_confirm": "Confirmar entrega parcial", "farm_cancel": "Cancelar solicitud parcial", "farm_status": "Estado FARM", "farm_drop": "Soltar madera (toda)",
    "target_ask": "¿A quién deseas controlar?", "target_individual": "Bot individual.",
    "target_all": "Todos los bots.", "bot_select_prompt": "Bot (número)",
    "bot_invalid": "Número de bot no válido.", "text_prompt": "Mensaje", "command_prompt": "Comando",
    "msg_sent_from": "Mensaje enviado desde {name}.", "cmd_sent_from": "Comando enviado desde {name}: {cmd}",
    "msg_queued_from": "Mensaje en cola para {name}; se enviará cuando esté listo.",
    "cmd_queued_from": "Comando en cola para {name}: {cmd} (se enviará cuando esté listo).",
    "bot_not_connected": "El bot {name} no está conectado.",
    "panel_queued_sent": "Enviado desde la cola: {text}",
    "no_bots_connected": "No hay bots conectados ahora mismo.", "choose_option": "Elige una opción",
    "skin_menu_consult": "Consultar skin actual", "skin_menu_random": "Skin aleatoria nueva",
    "skin_menu_route": "Seleccionar mediante ruta", "skin_current": "{name}: {skin} ({source})",
    "skin_changed": "Skin de {name} cambiada a {skin} (reconectando automáticamente...)",
    "manage_view": "Ver estado", "manage_reconnect": "Reconectar este bot",
    "manage_change_skin": "Cambiar a skin aleatoria", "manage_disconnect": "Desconectar este bot",
    "state_label": "Estado", "skin_label": "Skin", "movement_label": "Movimiento", "position_label": "Posición",
    "watch_hint": "Vigilancia: pulsa Enter para volver al menú (CTRL+C para salir)",
    "recent_messages": "Mensajes recientes",
    "input_closed_exit": "Entrada cerrada: saliendo ordenadamente...",
    "bot_reconnected": "{name} se está reconectando...", "bot_disconnected_ok": "{name} desconectado.",
    "log_login_success": "LOGIN_SUCCESS del servidor", "log_startgame": "StartGame recibido",
    "log_radius": "RequestChunkRadius(5) enviado",
    "log_spawn": "Bot conectado correctamente (dentro del mundo)",
    "log_connecting": "Conectando al servidor...",
    "log_login_sent": "Sesión iniciada (protocolo {proto})",
    "log_command_sent": "Comando enviado: {cmd}",
    "log_messages_completed": "Mensajes completados: {n} veces",
    "log_times_zero": "Veces a decir = 0: no se envía mensaje personalizado",
    "log_auth_switch": "El servidor pide el otro comando de auth; enviado: {cmd}",
    "failed_prefix": "FALLIDO", "move_target_log": "moviendo hacia ({x}, {z})",
    "pos_corrected_log": "posición corregida por el servidor",
    "log_respawn": "Bot muerto: reviviendo en el spawn",
    "step_of": "Paso {n} de {t}", "sum_title": "CONFIGURACIÓN DEL SERVIDOR",
    "mode_farm": "Bots Farm", "prompt_farm_user": "Tu usuario exacto en el servidor",
    "prompt_farm_material": "¿Qué material quieres?", "prompt_farm_amount": "¿Qué cantidad?",
    "farm_material_wood": "Madera de todos los árboles (troncos)",
    "farm_invalid_user": "Usuario no válido: usa letras, números o guión bajo.",
    "farm_invalid_amount": "Cantidad no válida: escribe un número entero mayor que 0.",
    "mode_pvp": "Bots PvP",
    "prompt_owner": "Tu usuario exacto en el servidor (protegido)",
    "invalid_owner": "Usuario no válido: usa letras, números o guión bajo (máx. 20).",
    "sum_owner": "Dueño protegido",
    "pvp_title": "========== PANEL PVP ==========",
    "pvp_attack_approachers": "Atacar a los que se acerquen",
    "pvp_attack_users": "Atacar usuarios específicos (lista del servidor)",
    "pvp_status": "Estado PvP",
    "pvp_exit": "Volver / Salir",
    "pvp_mode_approachers": "Atacar aproximadores",
    "pvp_mode_users": "Atacar usuarios de la lista",
    "pvp_inactive": "inactivo",
    "pvp_active_on": "activado",
    "pvp_active_off": "desactivado",
    "pvp_no_players": "No hay jugadores visibles en el servidor.",
    "pvp_select_users": "Selecciona usuarios por número o nombre (separados por coma o espacio)",
    "pvp_users_selected": "Objetivos seleccionados: {users}",
    "pvp_owner_protected": "El dueño {name} está protegido y no puede ser atacado.",
    "pvp_no_targets": "ninguno",
    "pvp_status_line": "{name}: {state} | modo: {mode} | objetivos: {targets} | hp: {hp}",
    "mode_money": "Money",
    "prompt_money_command": "¿Qué comando utiliza tu servidor para pagar dinero?",
    "prompt_money_user": "¿Cuál es tu user?",
    "prompt_money_amount": "¿Cuánto dinero se asigna por defecto?",
    "prompt_money_count": "¿Cuántos bots?",
    "invalid_money_command": "Comando no válido: escríbelo sin saltos de línea (máx. 50 caracteres).",
    "invalid_money_user": "Usuario no válido: usa letras, números o guión bajo (máx. 20).",
    "invalid_money_amount": "Cantidad no válida: escribe un número entero mayor que 0.",
    "sum_money_command": "Comando de pago",
    "sum_money_user": "User",
    "sum_money_amount": "Cantidad por defecto",
    "log_money_sent": "Comando de pago enviado: {cmd}",
}}
STRINGS["en"] = {
    "lang_detected": "Detected language: {name} ({code})",
    "lang_confirm": "Is this your language?",
    "lang_choose_title": "Choose your language:",
    "opt_yes": "Yes.", "opt_no": "No.", "opt_no_other": "No, choose another language.",
    "invalid_option": "Invalid option, please try again.",
    "intro_config": "Enter your local server details.",
    "empty_hint": "Leave a field empty to use the remembered value in brackets.",
    "prompt_ip": "Server IP", "prompt_port": "Port", "prompt_count": "Amount",
    "prompt_bot_name": "Bot name", "prompt_message": "Join messages (No/message)",
    "prompt_times": "Times to say", "prompt_delay": "Delay (seconds)",
    "invalid_ip": "Invalid value: enter an IPv4 address or a resolvable hostname.",
    "invalid_port": "Invalid port: must be between 1 and 65535.",
    "invalid_count": "Invalid amount: positive number (safe maximum {max}).",
    "invalid_name": "Invalid name: use letters, numbers or _ (max. 11).",
    "invalid_message_long": "Message too long (max. 500 characters).",
    "invalid_times": "Invalid times: enter a number >= 0 (0 = do not send) or 'indefinido'.",
    "invalid_delay": "Invalid delay: enter 0 or more seconds (e.g. 0.5, 2, 5).",
    "mode_title": "Select mode", "mode_normal": "Normal bots", "mode_v2": "Bots V2",
    "mode_chosen_normal": "Normal mode selected. Your configuration is kept.",
    "v2_warn_title": "WARNING!",
    "v2_warn_body": "That is too many bots to really control with the V2 system.",
    "v2_warn_question": "Do you really want to continue?",
    "skin_ask": "Do you want to select a specific skin by giving its path?",
    "skin_opt_yes": "Yes: enter the skin path.", "skin_opt_no": "No: use random skins.",
    "skin_path_prompt": "Skin path", "skin_not_found": "File does not exist: {path}",
    "skin_invalid": "Invalid skin: {err}",
    "skin_err_dims": "Invalid dimensions: {w}x{h} (64x32, or classic 128x64, expected)",
    "skin_err_modern": "128x128 format is not compatible with PE 0.15.10 (use a classic 64x32 skin)",
    "skin_err_interlace": "Interlaced (interlace) PNG not supported",
    "skin_err_big": "Image too large ({w}x{h})",
    "skin_err_decode": "Could not read the PNG: {err}",
    "skin_folder_skip": "Folder skin skipped ({file}): {err}",
    "skin_log": "Skin: {name} ({source})",
    "move_ask": "What behaviour do you want to use?",
    "move_opt_wander": "Walk around randomly.", "move_opt_near": "Walk near their position.",
    "move_opt_still": "Stay still.", "move_opt_goto": "Go to a destination.", "move_opt_paused": "Start paused.", "move_goto_prompt": "Destination (x,z or player name)",
    "move_mode_wander": "wandering randomly", "move_mode_near": "walking nearby", "move_mode_still": "still", "move_mode_goto": "go to a destination", "move_mode_paused": "paused",
    "sum_server": "Server", "sum_port": "Port", "sum_bots": "Bots", "sum_bot_name": "Bot name",
    "sum_mode": "Mode", "sum_skin": "Skin", "sum_movement": "Movement",
    "sum_messages": "Messages", "sum_times": "Times to say", "sum_delay": "Delay",
    "sum_no_messages": "No", "sum_no_messages_suffix": "— (no messages)",
    "sum_times_infinite": "indefinite (infinitely)",
    "sum_skin_route": "path: {path}", "sum_skin_random": "random (a different one per bot)",
    "starting": "Starting...", "ctrlc_received": "CTRL+C received: stopping bots cleanly...",
    "stopped_ctrlc": "Stopped with CTRL+C.", "stopped_all": "All bots have finished.",
    "status_title": "========== MCBOT STATUS ==========",
    "status_configured": "Bots configured", "status_active": "Bots active",
    "status_connected": "Bots connected", "status_disconnected": "Bots disconnected",
    "status_running": "RUNNING", "status_press": "Press CTRL + C to stop.",
    "final_title": "========== MCBOT STATUS (FINAL) ==========",
    "admin_title": "ADMINISTRATION MENU — BOTS V2",
    "admin_speak": "Talk", "admin_commands": "Run commands", "admin_move": "Movement",
    "admin_skins": "Skins", "admin_manage": "Manage bots", "admin_status": "Status",
    "admin_back": "Back", "admin_watch": "Live watch (Enter returns to menu)", "admin_exit": "Exit", "admin_farm": "FARM — enable, modes and status", "farm_activate": "Enable FARM", "farm_deactivate": "Disable FARM", "farm_auto": "AUTOMATIC mode", "farm_partial": "PARTIAL AUTOMATIC mode", "farm_confirm": "Confirm partial delivery", "farm_cancel": "Cancel partial request", "farm_status": "FARM status", "farm_drop": "Drop all wood",
    "target_ask": "Who do you want to control?", "target_individual": "Individual bot.",
    "target_all": "All bots.", "bot_select_prompt": "Bot (number)",
    "bot_invalid": "Invalid bot number.", "text_prompt": "Message", "command_prompt": "Command",
    "msg_sent_from": "Message sent from {name}.", "cmd_sent_from": "Command sent from {name}: {cmd}",
    "msg_queued_from": "Message queued for {name}; it will be sent when ready.",
    "cmd_queued_from": "Command queued for {name}: {cmd} (it will be sent when ready).",
    "bot_not_connected": "Bot {name} is not connected.",
    "panel_queued_sent": "Sent from queue: {text}",
    "no_bots_connected": "No bots are connected right now.", "choose_option": "Choose an option",
    "skin_menu_consult": "See current skin", "skin_menu_random": "New random skin",
    "skin_menu_route": "Select by path", "skin_current": "{name}: {skin} ({source})",
    "skin_changed": "Skin of {name} changed to {skin} (auto-reconnecting...)",
    "manage_view": "See status", "manage_reconnect": "Reconnect this bot",
    "manage_change_skin": "Change to a random skin", "manage_disconnect": "Disconnect this bot",
    "state_label": "State", "skin_label": "Skin", "movement_label": "Movement", "position_label": "Position",
    "watch_hint": "Watch mode: press Enter to go back to the menu (CTRL+C to exit)",
    "recent_messages": "Recent messages",
    "input_closed_exit": "Input closed: exiting cleanly...",
    "bot_reconnected": "{name} is reconnecting...", "bot_disconnected_ok": "{name} disconnected.",
    "log_login_success": "LOGIN_SUCCESS from the server", "log_startgame": "StartGame received",
    "log_radius": "RequestChunkRadius(5) sent",
    "log_spawn": "Bot connected correctly (inside the world)",
    "log_connecting": "Connecting to the server...",
    "log_login_sent": "Session started (protocol {proto})",
    "log_command_sent": "Command sent: {cmd}",
    "log_messages_completed": "Messages completed: {n} times",
    "log_times_zero": "Times to say = 0: custom message will not be sent",
    "log_auth_switch": "The server asks for the other auth command; sent: {cmd}",
    "failed_prefix": "FAILED", "move_target_log": "moving towards ({x}, {z})",
    "pos_corrected_log": "position corrected by the server",
    "log_respawn": "Bot died: respawning at spawn",
    "step_of": "Step {n} of {t}", "sum_title": "SERVER CONFIGURATION",
    "mode_farm": "Farm Bots", "prompt_farm_user": "Your exact username on the server",
    "prompt_farm_material": "Which material do you want?", "prompt_farm_amount": "How many?",
    "farm_material_wood": "Wood from all trees (logs)",
    "farm_invalid_user": "Invalid username: use letters, numbers or underscore.",
    "farm_invalid_amount": "Invalid amount: enter an integer greater than 0.",
    "mode_pvp": "PvP Bots",
    "prompt_owner": "Your exact username on the server (protected)",
    "invalid_owner": "Invalid username: use letters, numbers or underscore (max. 20).",
    "sum_owner": "Protected owner",
    "pvp_title": "========== PVP PANEL ==========",
    "pvp_attack_approachers": "Attack approachers",
    "pvp_attack_users": "Attack specific users (server list)",
    "pvp_status": "PvP status",
    "pvp_exit": "Back / Exit",
    "pvp_mode_approachers": "Attack approachers",
    "pvp_mode_users": "Attack users from list",
    "pvp_inactive": "inactive",
    "pvp_active_on": "enabled",
    "pvp_active_off": "disabled",
    "pvp_no_players": "No visible players on the server.",
    "pvp_select_users": "Select users by number or name (comma or space separated)",
    "pvp_users_selected": "Selected targets: {users}",
    "pvp_owner_protected": "Owner {name} is protected and cannot be attacked.",
    "pvp_no_targets": "none",
    "pvp_status_line": "{name}: {state} | mode: {mode} | targets: {targets} | hp: {hp}",
    "mode_money": "Money",
    "prompt_money_command": "What command does your server use to pay money?",
    "prompt_money_user": "What is your user?",
    "prompt_money_amount": "How much money is given by default?",
    "prompt_money_count": "How many bots?",
    "invalid_money_command": "Invalid command: enter it without line breaks (max 50 characters).",
    "invalid_money_user": "Invalid user: use letters, numbers or underscore (max 20).",
    "invalid_money_amount": "Invalid amount: enter an integer greater than 0.",
    "sum_money_command": "Payment command",
    "sum_money_user": "User",
    "sum_money_amount": "Default amount",
    "log_money_sent": "Payment command sent: {cmd}",
}
STRINGS["pt"] = {
    "lang_detected": "Idioma detectado: {name} ({code})",
    "lang_confirm": "Este é o seu idioma?",
    "lang_choose_title": "Escolha seu idioma:",
    "opt_yes": "Sim.", "opt_no": "Não.", "opt_no_other": "Não, escolher outro idioma.",
    "invalid_option": "Opção inválida, tente novamente.",
    "intro_config": "Introduza os dados do seu servidor local.",
    "empty_hint": "Deixe um campo vazio para usar o valor lembrado entre colchetes.",
    "prompt_ip": "IP do servidor", "prompt_port": "Porta", "prompt_count": "Quantidade",
    "prompt_bot_name": "Nome dos bots", "prompt_message": "Mensagens ao entrar (No/mensagem)",
    "prompt_times": "Vezes a dizer", "prompt_delay": "Delay (segundos)",
    "invalid_ip": "Valor inválido: escreva um IPv4 ou um hostname resolúvel.",
    "invalid_port": "Porta inválida: deve estar entre 1 e 65535.",
    "invalid_count": "Quantidade inválida: número positivo (máximo seguro {max}).",
    "invalid_name": "Nome inválido: use letras, números ou _ (máx. 11).",
    "invalid_message_long": "Mensagem muito longa (máx. 500 caracteres).",
    "invalid_times": "Vezes inválido: escreva um número >= 0 (0 = não enviar) ou 'indefinido'.",
    "invalid_delay": "Delay inválido: escreva 0 ou mais segundos (ex.: 0.5, 2, 5).",
    "mode_title": "Selecione o modo", "mode_normal": "Bots normais", "mode_v2": "Bots V2",
    "mode_chosen_normal": "Modo normal selecionado. A sua configuração é mantida.",
    "v2_warn_title": "AVISO!",
    "v2_warn_body": "São demasiados bots para controlar realmente com o sistema V2.",
    "v2_warn_question": "Deseja mesmo continuar?",
    "skin_ask": "Deseja selecionar uma skin específica indicando o seu caminho?",
    "skin_opt_yes": "Sim: introduzir o caminho da skin.", "skin_opt_no": "Não: usar skins aleatórias.",
    "skin_path_prompt": "Caminho da skin", "skin_not_found": "O arquivo não existe: {path}",
    "skin_invalid": "Skin inválida: {err}",
    "skin_err_dims": "Dimensões inválidas: {w}x{h} (esperado 64x32, ou clássico 128x64)",
    "skin_err_modern": "Formato 128x128 não compatível com PE 0.15.10 (use uma skin clássica 64x32)",
    "skin_err_interlace": "PNG entrelaçado (interlace) não suportado",
    "skin_err_big": "Imagem demasiado grande ({w}x{h})",
    "skin_err_decode": "Não foi possível ler o PNG: {err}",
    "skin_folder_skip": "Skin da pasta ignorada ({file}): {err}",
    "skin_log": "Skin: {name} ({source})",
    "move_ask": "Que comportamento deseja utilizar?",
    "move_opt_wander": "Caminhar aleatoriamente.", "move_opt_near": "Caminhar perto da sua posição.",
    "move_opt_still": "Ficar parado.", "move_opt_goto": "Ir a um destino.", "move_opt_paused": "Comecar pausado.", "move_goto_prompt": "Destino (x,z ou nome do jogador)",
    "move_mode_wander": "a caminhar aleatoriamente", "move_mode_near": "a caminhar por perto", "move_mode_still": "parado", "move_mode_goto": "ir a um destino", "move_mode_paused": "pausado",
    "sum_server": "Servidor", "sum_port": "Porta", "sum_bots": "Bots", "sum_bot_name": "Nome dos bots",
    "sum_mode": "Modo", "sum_skin": "Skin", "sum_movement": "Movimento",
    "sum_messages": "Mensagens", "sum_times": "Vezes a dizer", "sum_delay": "Delay",
    "sum_no_messages": "Não", "sum_no_messages_suffix": "— (sem mensagens)",
    "sum_times_infinite": "indefinido (infinitamente)",
    "sum_skin_route": "caminho: {path}", "sum_skin_random": "aleatórias (uma diferente por bot)",
    "starting": "A iniciar...", "ctrlc_received": "CTRL+C recebido: a parar os bots ordenadamente...",
    "stopped_ctrlc": "Parado com CTRL+C.", "stopped_all": "Todos os bots terminaram.",
    "status_title": "========== MCBOT STATUS ==========",
    "status_configured": "Bots configurados", "status_active": "Bots ativos",
    "status_connected": "Bots ligados", "status_disconnected": "Bots desligados",
    "status_running": "EM EXECUÇÃO", "status_press": "Prima CTRL + C para parar.",
    "final_title": "========== MCBOT STATUS (FINAL) ==========",
    "admin_title": "MENU DE ADMINISTRAÇÃO — BOTS V2",
    "admin_speak": "Falar", "admin_commands": "Executar comandos", "admin_move": "Movimento",
    "admin_skins": "Skins", "admin_manage": "Gerir bots", "admin_status": "Estado",
    "admin_back": "Voltar", "admin_watch": "Vigilância em direto (Enter volta ao menu)", "admin_exit": "Sair", "admin_farm": "FARM — ativar, modos e estado", "farm_activate": "Ativar FARM", "farm_deactivate": "Desativar FARM", "farm_auto": "Modo AUTOMÁTICO", "farm_partial": "Modo AUTOMÁTICO PARCIAL", "farm_confirm": "Confirmar entrega parcial", "farm_cancel": "Cancelar solicitação parcial", "farm_status": "Estado FARM", "farm_drop": "Soltar madeira (toda)",
    "target_ask": "Quem deseja controlar?", "target_individual": "Bot individual.",
    "target_all": "Todos os bots.", "bot_select_prompt": "Bot (número)",
    "bot_invalid": "Número de bot inválido.", "text_prompt": "Mensagem", "command_prompt": "Comando",
    "msg_sent_from": "Mensagem enviada de {name}.", "cmd_sent_from": "Comando enviado de {name}: {cmd}",
    "msg_queued_from": "Mensagem em fila para {name}; será enviada quando estiver pronto.",
    "cmd_queued_from": "Comando em fila para {name}: {cmd} (será enviado quando estiver pronto).",
    "bot_not_connected": "O bot {name} não está conectado.",
    "panel_queued_sent": "Enviado da fila: {text}",
    "no_bots_connected": "Não há bots ligados neste momento.", "choose_option": "Escolha uma opção",
    "skin_menu_consult": "Ver skin atual", "skin_menu_random": "Nova skin aleatória",
    "skin_menu_route": "Selecionar por caminho", "skin_current": "{name}: {skin} ({source})",
    "skin_changed": "Skin de {name} alterada para {skin} (reconetando automaticamente...)",
    "manage_view": "Ver estado", "manage_reconnect": "Reconetar este bot",
    "manage_change_skin": "Mudar para skin aleatória", "manage_disconnect": "Desligar este bot",
    "state_label": "Estado", "skin_label": "Skin", "movement_label": "Movimento", "position_label": "Posição",
    "watch_hint": "Vigilância: prima Enter para voltar ao menu (CTRL+C para sair)",
    "recent_messages": "Mensagens recentes",
    "input_closed_exit": "Entrada fechada: a sair ordenadamente...",
    "bot_reconnected": "{name} está a reconetar...", "bot_disconnected_ok": "{name} desligado.",
    "log_login_success": "LOGIN_SUCCESS do servidor", "log_startgame": "StartGame recebido",
    "log_radius": "RequestChunkRadius(5) enviado",
    "log_spawn": "Bot ligado corretamente (dentro do mundo)",
    "log_connecting": "A ligar ao servidor...",
    "log_login_sent": "Sessão iniciada (protocolo {proto})",
    "log_command_sent": "Comando enviado: {cmd}",
    "log_messages_completed": "Mensagens concluídas: {n} vezes",
    "log_times_zero": "Vezes a dizer = 0: mensagem personalizada não será enviada",
    "log_auth_switch": "O servidor pede o outro comando de auth; enviado: {cmd}",
    "failed_prefix": "FALHOU", "move_target_log": "a mover para ({x}, {z})",
    "pos_corrected_log": "posição corrigida pelo servidor",
    "log_respawn": "Bot morreu: revivendo no spawn",
    "step_of": "Passo {n} de {t}", "sum_title": "CONFIGURAÇÃO DO SERVIDOR",
    "mode_farm": "Bots Farm", "prompt_farm_user": "O seu nome de usuário exato no servidor",
    "prompt_farm_material": "Qual material você quer?", "prompt_farm_amount": "Qual quantidade?",
    "farm_material_wood": "Madeira de todas as árvores (troncos)",
    "farm_invalid_user": "Usuário inválido: use letras, números ou sublinhado.",
    "farm_invalid_amount": "Quantidade inválida: digite um número inteiro maior que 0.",
    "mode_pvp": "Bots PvP",
    "prompt_owner": "Seu nome de usuário exato no servidor (protegido)",
    "invalid_owner": "Usuário inválido: use letras, números ou sublinhado (máx. 20).",
    "sum_owner": "Dono protegido",
    "pvp_title": "========== PAINEL PVP ==========",
    "pvp_attack_approachers": "Atacar quem se aproximar",
    "pvp_attack_users": "Atacar usuários específicos (lista do servidor)",
    "pvp_status": "Status PvP",
    "pvp_exit": "Voltar / Sair",
    "pvp_mode_approachers": "Atacar aproximadores",
    "pvp_mode_users": "Atacar usuários da lista",
    "pvp_inactive": "inativo",
    "pvp_active_on": "ativado",
    "pvp_active_off": "desativado",
    "pvp_no_players": "Nenhum jogador visível no servidor.",
    "pvp_select_users": "Selecione usuários por número ou nome (separados por vírgula ou espaço)",
    "pvp_users_selected": "Alvos selecionados: {users}",
    "pvp_owner_protected": "O dono {name} está protegido e não pode ser atacado.",
    "pvp_no_targets": "nenhum",
    "pvp_status_line": "{name}: {state} | modo: {mode} | alvos: {targets} | hp: {hp}",
    "mode_money": "Money",
    "prompt_money_command": "Que comando o teu servidor usa para pagar dinheiro?",
    "prompt_money_user": "Qual é o teu user?",
    "prompt_money_amount": "Quanto dinheiro é atribuído por predefinição?",
    "prompt_money_count": "Quantos bots?",
    "invalid_money_command": "Comando inválido: escreve-o sem quebras de linha (máx. 50 caracteres).",
    "invalid_money_user": "Utilizador inválido: usa letras, números ou sublinhado (máx. 20).",
    "invalid_money_amount": "Quantidade inválida: escreve um número inteiro maior que 0.",
    "sum_money_command": "Comando de pagamento",
    "sum_money_user": "User",
    "sum_money_amount": "Quantidade predefinida",
    "log_money_sent": "Comando de pagamento enviado: {cmd}",
}
STRINGS["de"] = {
    "lang_detected": "Erkannte Sprache: {name} ({code})",
    "lang_confirm": "Ist das Ihre Sprache?",
    "lang_choose_title": "Wählen Sie Ihre Sprache:",
    "opt_yes": "Ja.", "opt_no": "Nein.", "opt_no_other": "Nein, eine andere Sprache wählen.",
    "invalid_option": "Ungültige Option, bitte erneut versuchen.",
    "intro_config": "Geben Sie die Daten Ihres lokalen Servers ein.",
    "empty_hint": "Lassen Sie ein Feld leer, um den gespeicherten Wert in Klammern zu verwenden.",
    "prompt_ip": "Server-IP", "prompt_port": "Port", "prompt_count": "Anzahl",
    "prompt_bot_name": "Bot-Name", "prompt_message": "Nachrichten beim Beitreten (No/Nachricht)",
    "prompt_times": "Mal sagen", "prompt_delay": "Delay (Sekunden)",
    "invalid_ip": "Ungültiger Wert: geben Sie eine IPv4-Adresse oder einen auflösbaren Hostnamen ein.",
    "invalid_port": "Ungültiger Port: muss zwischen 1 und 65535 liegen.",
    "invalid_count": "Ungültige Anzahl: positive Zahl (sicheres Maximum {max}).",
    "invalid_name": "Ungültiger Name: Buchstaben, Zahlen oder _ verwenden (max. 11).",
    "invalid_message_long": "Nachricht zu lang (max. 500 Zeichen).",
    "invalid_times": "Ungültige Anzahl: Zahl >= 0 eingeben (0 = nicht senden) oder 'indefinido'.",
    "invalid_delay": "Ungültiges Delay: 0 oder mehr Sekunden eingeben (z. B. 0.5, 2, 5).",
    "mode_title": "Modus wählen", "mode_normal": "Normale Bots", "mode_v2": "Bots V2",
    "mode_chosen_normal": "Normaler Modus gewählt. Ihre Konfiguration bleibt erhalten.",
    "v2_warn_title": "WARNUNG!",
    "v2_warn_body": "Das sind zu viele Bots, um sie mit dem V2-System wirklich zu kontrollieren.",
    "v2_warn_question": "Möchten Sie wirklich fortfahren?",
    "skin_ask": "Möchten Sie einen bestimmten Skin über seinen Pfad auswählen?",
    "skin_opt_yes": "Ja: Skin-Pfad eingeben.", "skin_opt_no": "Nein: zufällige Skins verwenden.",
    "skin_path_prompt": "Skin-Pfad", "skin_not_found": "Datei existiert nicht: {path}",
    "skin_invalid": "Ungültiger Skin: {err}",
    "skin_err_dims": "Ungültige Abmessungen: {w}x{h} (64x32 oder klassisch 128x64 erwartet)",
    "skin_err_modern": "128x128-Format ist mit PE 0.15.10 nicht kompatibel (klassischen 64x32-Skin verwenden)",
    "skin_err_interlace": "Interlaced PNG (interlace) wird nicht unterstützt",
    "skin_err_big": "Bild zu groß ({w}x{h})",
    "skin_err_decode": "PNG konnte nicht gelesen werden: {err}",
    "skin_folder_skip": "Ordner-Skin übersprungen ({file}): {err}",
    "skin_log": "Skin: {name} ({source})",
    "move_ask": "Welches Verhalten möchten Sie verwenden?",
    "move_opt_wander": "Zufällig laufen.", "move_opt_near": "Nahe ihrer Position laufen.",
    "move_opt_still": "Still stehen bleiben.", "move_opt_goto": "Zu einem Ziel laufen.", "move_opt_paused": "Pausiert starten.", "move_goto_prompt": "Ziel (x,z oder Spielername)",
    "move_mode_wander": "läuft zufällig", "move_mode_near": "läuft in der Nähe", "move_mode_still": "steht still", "move_mode_goto": "zu einem Ziel laufen", "move_mode_paused": "pausiert",
    "sum_server": "Server", "sum_port": "Port", "sum_bots": "Bots", "sum_bot_name": "Bot-Name",
    "sum_mode": "Modus", "sum_skin": "Skin", "sum_movement": "Bewegung",
    "sum_messages": "Nachrichten", "sum_times": "Mal sagen", "sum_delay": "Delay",
    "sum_no_messages": "Nein", "sum_no_messages_suffix": "— (keine Nachrichten)",
    "sum_times_infinite": "unbegrenzt (unendlich)",
    "sum_skin_route": "Pfad: {path}", "sum_skin_random": "zufällig (jeder Bot eine andere)",
    "starting": "Wird gestartet...", "ctrlc_received": "STRG+C empfangen: Bots werden ordnungsgemäß gestoppt...",
    "stopped_ctrlc": "Mit STRG+C gestoppt.", "stopped_all": "Alle Bots sind beendet.",
    "status_title": "========== MCBOT STATUS ==========",
    "status_configured": "Bots konfiguriert", "status_active": "Bots aktiv",
    "status_connected": "Bots verbunden", "status_disconnected": "Bots getrennt",
    "status_running": "LÄUFT", "status_press": "STRG + C drücken zum Stoppen.",
    "final_title": "========== MCBOT STATUS (FINAL) ==========",
    "admin_title": "VERWALTUNGSMENÜ — BOTS V2",
    "admin_speak": "Sprechen", "admin_commands": "Befehle ausführen", "admin_move": "Bewegung",
    "admin_skins": "Skins", "admin_manage": "Bots verwalten", "admin_status": "Status",
    "admin_back": "Zurück", "admin_watch": "Live-Überwachung (Enter kehrt zum Menü zurück)", "admin_exit": "Beenden", "admin_farm": "FARM — aktivieren, Modi und Status", "farm_activate": "FARM aktivieren", "farm_deactivate": "FARM deaktivieren", "farm_auto": "AUTOMATISCHER Modus", "farm_partial": "TEILAUTOMATISCHER Modus", "farm_confirm": "Teillieferung bestätigen", "farm_cancel": "Teilantrag abbrechen", "farm_status": "FARM-Status", "farm_drop": "Alles Holz abwerfen",
    "target_ask": "Wen möchten Sie steuern?", "target_individual": "Einzelner Bot.",
    "target_all": "Alle Bots.", "bot_select_prompt": "Bot (Nummer)",
    "bot_invalid": "Ungültige Bot-Nummer.", "text_prompt": "Nachricht", "command_prompt": "Befehl",
    "msg_sent_from": "Nachricht von {name} gesendet.", "cmd_sent_from": "Befehl von {name} gesendet: {cmd}",
    "msg_queued_from": "Nachricht für {name} in Warteschlange; wird gesendet, sobald der Bot bereit ist.",
    "cmd_queued_from": "Befehl für {name} in Warteschlange: {cmd} (wird gesendet, sobald der Bot bereit ist).",
    "bot_not_connected": "Bot {name} ist nicht verbunden.",
    "panel_queued_sent": "Aus Warteschlange gesendet: {text}",
    "no_bots_connected": "Derzeit sind keine Bots verbunden.", "choose_option": "Wählen Sie eine Option",
    "skin_menu_consult": "Aktuellen Skin ansehen", "skin_menu_random": "Neuer zufälliger Skin",
    "skin_menu_route": "Über Pfad auswählen", "skin_current": "{name}: {skin} ({source})",
    "skin_changed": "Skin von {name} zu {skin} geändert (automatische Wiederverbindung...)",
    "manage_view": "Status ansehen", "manage_reconnect": "Diesen Bot neu verbinden",
    "manage_change_skin": "Zu zufälligem Skin wechseln", "manage_disconnect": "Diesen Bot trennen",
    "state_label": "Status", "skin_label": "Skin", "movement_label": "Bewegung", "position_label": "Position",
    "watch_hint": "Überwachung: Enter drücken, um zum Menü zurückzukehren (STRG+C zum Beenden)",
    "recent_messages": "Aktuelle Nachrichten",
    "input_closed_exit": "Eingabe geschlossen: wird ordnungsgemäß beendet...",
    "bot_reconnected": "{name} verbindet sich erneut...", "bot_disconnected_ok": "{name} getrennt.",
    "log_login_success": "LOGIN_SUCCESS vom Server", "log_startgame": "StartGame empfangen",
    "log_radius": "RequestChunkRadius(5) gesendet",
    "log_spawn": "Bot erfolgreich verbunden (in der Welt)",
    "log_connecting": "Verbinde mit dem Server...",
    "log_login_sent": "Sitzung gestartet (Protokoll {proto})",
    "log_command_sent": "Befehl gesendet: {cmd}",
    "log_messages_completed": "Nachrichten abgeschlossen: {n} Mal",
    "log_times_zero": "Mal sagen = 0: eigene Nachricht wird nicht gesendet",
    "log_auth_switch": "Der Server verlangt den anderen Auth-Befehl; gesendet: {cmd}",
    "failed_prefix": "FEHLGESCHLAGEN", "move_target_log": "bewegt sich nach ({x}, {z})",
    "pos_corrected_log": "Position vom Server korrigiert",
    "log_respawn": "Bot gestorben: zurück am Spawn",
    "step_of": "Schritt {n} von {t}", "sum_title": "SERVERKONFIGURATION",
    "mode_farm": "Farm-Bots", "prompt_farm_user": "Dein exakter Benutzername auf dem Server",
    "prompt_farm_material": "Welches Material möchtest du?", "prompt_farm_amount": "Welche Menge?",
    "farm_material_wood": "Holz von allen Bäumen (Stämme)",
    "farm_invalid_user": "Ungültiger Benutzername: Buchstaben, Zahlen oder Unterstrich.",
    "farm_invalid_amount": "Ungültige Menge: gib eine ganze Zahl größer als 0 ein.",
    "mode_pvp": "PvP-Bots",
    "prompt_owner": "Dein exakter Benutzername auf dem Server (geschützt)",
    "invalid_owner": "Ungültiger Benutzername: Buchstaben, Zahlen oder Unterstrich (max. 20).",
    "sum_owner": "Geschützter Besitzer",
    "pvp_title": "========== PVP-MENÜ ==========",
    "pvp_attack_approachers": "Sich nähernde Spieler angreifen",
    "pvp_attack_users": "Bestimmte Spieler angreifen (Serverliste)",
    "pvp_status": "PvP-Status",
    "pvp_exit": "Zurück / Beenden",
    "pvp_mode_approachers": "Angreifer angreifen",
    "pvp_mode_users": "Spieler aus Liste angreifen",
    "pvp_inactive": "inaktiv",
    "pvp_active_on": "aktiviert",
    "pvp_active_off": "deaktiviert",
    "pvp_no_players": "Keine sichtbaren Spieler auf dem Server.",
    "pvp_select_users": "Spieler per Nummer oder Name wählen (durch Komma oder Leerzeichen getrennt)",
    "pvp_users_selected": "Ausgewählte Ziele: {users}",
    "pvp_owner_protected": "Besitzer {name} ist geschützt und kann nicht angegriffen werden.",
    "pvp_no_targets": "keine",
    "pvp_status_line": "{name}: {state} | Modus: {mode} | Ziele: {targets} | HP: {hp}",
    "mode_money": "Money",
    "prompt_money_command": "Welchen Befehl verwendet dein Server, um Geld zu zahlen?",
    "prompt_money_user": "Wie lautet dein User?",
    "prompt_money_amount": "Wie viel Geld wird standardmäßig zugewiesen?",
    "prompt_money_count": "Wie viele Bots?",
    "invalid_money_command": "Ungültiger Befehl: ohne Zeilenumbrüche eingeben (max. 50 Zeichen).",
    "invalid_money_user": "Ungültiger Benutzer: Buchstaben, Zahlen oder Unterstrich (max. 20).",
    "invalid_money_amount": "Ungültiger Betrag: gib eine ganze Zahl größer als 0 ein.",
    "sum_money_command": "Zahlungsbefehl",
    "sum_money_user": "User",
    "sum_money_amount": "Standardbetrag",
    "log_money_sent": "Zahlungsbefehl gesendet: {cmd}",
}
STRINGS["fr"] = {
    "lang_detected": "Langue détectée : {name} ({code})",
    "lang_confirm": "Est-ce votre langue ?",
    "lang_choose_title": "Choisissez votre langue :",
    "opt_yes": "Oui.", "opt_no": "Non.", "opt_no_other": "Non, choisir une autre langue.",
    "invalid_option": "Option invalide, veuillez réessayer.",
    "intro_config": "Entrez les informations de votre serveur local.",
    "empty_hint": "Laissez un champ vide pour utiliser la valeur enregistrée entre crochets.",
    "prompt_ip": "IP du serveur", "prompt_port": "Port", "prompt_count": "Quantité",
    "prompt_bot_name": "Nom des bots", "prompt_message": "Messages à l'arrivée (No/message)",
    "prompt_times": "Fois à dire", "prompt_delay": "Délai (secondes)",
    "invalid_ip": "Valeur invalide : entrez une IPv4 ou un nom d'hôte résoluble.",
    "invalid_port": "Port invalide : doit être entre 1 et 65535.",
    "invalid_count": "Quantité invalide : nombre positif (maximum sûr {max}).",
    "invalid_name": "Nom invalide : utilisez lettres, chiffres ou _ (max. 11).",
    "invalid_message_long": "Message trop long (max. 500 caractères).",
    "invalid_times": "Valeur invalide : entrez un nombre >= 0 (0 = ne pas envoyer) ou 'indefinido'.",
    "invalid_delay": "Délai invalide : entrez 0 seconde ou plus (ex. : 0.5, 2, 5).",
    "mode_title": "Choisissez le mode", "mode_normal": "Bots normaux", "mode_v2": "Bots V2",
    "mode_chosen_normal": "Mode normal sélectionné. Votre configuration est conservée.",
    "v2_warn_title": "ATTENTION !",
    "v2_warn_body": "C'est trop de bots à contrôler vraiment avec le système V2.",
    "v2_warn_question": "Voulez-vous vraiment continuer ?",
    "skin_ask": "Voulez-vous sélectionner un skin précis en indiquant son chemin ?",
    "skin_opt_yes": "Oui : saisir le chemin du skin.", "skin_opt_no": "Non : utiliser des skins aléatoires.",
    "skin_path_prompt": "Chemin du skin", "skin_not_found": "Le fichier n'existe pas : {path}",
    "skin_invalid": "Skin invalide : {err}",
    "skin_err_dims": "Dimensions invalides : {w}x{h} (64x32, ou classique 128x64, attendu)",
    "skin_err_modern": "Le format 128x128 n'est pas compatible avec PE 0.15.10 (utilisez un skin classique 64x32)",
    "skin_err_interlace": "PNG entrelacé (interlace) non pris en charge",
    "skin_err_big": "Image trop grande ({w}x{h})",
    "skin_err_decode": "Impossible de lire le PNG : {err}",
    "skin_folder_skip": "Skin du dossier ignoré ({file}) : {err}",
    "skin_log": "Skin : {name} ({source})",
    "move_ask": "Quel comportement souhaitez-vous utiliser ?",
    "move_opt_wander": "Marcher au hasard.", "move_opt_near": "Marcher près de leur position.",
    "move_opt_still": "Rester immobiles.", "move_opt_goto": "Aller à une destination.", "move_opt_paused": "Commencer en pause.", "move_goto_prompt": "Destination (x,z ou nom du joueur)",
    "move_mode_wander": "marche au hasard", "move_mode_near": "marche à proximité", "move_mode_still": "immobile", "move_mode_goto": "aller à une destination", "move_mode_paused": "en pause",
    "sum_server": "Serveur", "sum_port": "Port", "sum_bots": "Bots", "sum_bot_name": "Nom des bots",
    "sum_mode": "Mode", "sum_skin": "Skin", "sum_movement": "Mouvement",
    "sum_messages": "Messages", "sum_times": "Fois à dire", "sum_delay": "Délai",
    "sum_no_messages": "Non", "sum_no_messages_suffix": "— (aucun message)",
    "sum_times_infinite": "indéfini (infiniment)",
    "sum_skin_route": "chemin : {path}", "sum_skin_random": "aléatoires (un différent par bot)",
    "starting": "Démarrage...", "ctrlc_received": "CTRL+C reçu : arrêt ordonné des bots...",
    "stopped_ctrlc": "Arrêté avec CTRL+C.", "stopped_all": "Tous les bots ont terminé.",
    "status_title": "========== MCBOT STATUS ==========",
    "status_configured": "Bots configurés", "status_active": "Bots actifs",
    "status_connected": "Bots connectés", "status_disconnected": "Bots déconnectés",
    "status_running": "EN COURS", "status_press": "Appuyez sur CTRL + C pour arrêter.",
    "final_title": "========== MCBOT STATUS (FINAL) ==========",
    "admin_title": "MENU D'ADMINISTRATION — BOTS V2",
    "admin_speak": "Parler", "admin_commands": "Exécuter des commandes", "admin_move": "Mouvement",
    "admin_skins": "Skins", "admin_manage": "Gérer les bots", "admin_status": "État",
    "admin_back": "Retour", "admin_watch": "Surveillance en direct (Entrée revient au menu)", "admin_exit": "Quitter", "admin_farm": "FARM — activer, modes et état", "farm_activate": "Activer FARM", "farm_deactivate": "Désactiver FARM", "farm_auto": "Mode AUTOMATIQUE", "farm_partial": "Mode AUTOMATIQUE PARTIEL", "farm_confirm": "Confirmer la livraison partielle", "farm_cancel": "Annuler la demande partielle", "farm_status": "État FARM", "farm_drop": "Tout lâcher le bois",
    "target_ask": "Qui souhaitez-vous contrôler ?", "target_individual": "Bot individuel.",
    "target_all": "Tous les bots.", "bot_select_prompt": "Bot (numéro)",
    "bot_invalid": "Numéro de bot invalide.", "text_prompt": "Message", "command_prompt": "Commande",
    "msg_sent_from": "Message envoyé depuis {name}.", "cmd_sent_from": "Commande envoyée depuis {name} : {cmd}",
    "msg_queued_from": "Message en file pour {name} ; il sera envoyé dès qu'il sera prêt.",
    "cmd_queued_from": "Commande en file pour {name} : {cmd} (elle sera envoyée dès qu'il sera prêt).",
    "bot_not_connected": "Le bot {name} n'est pas connecté.",
    "panel_queued_sent": "Envoyé depuis la file : {text}",
    "no_bots_connected": "Aucun bot n'est connecté pour le moment.", "choose_option": "Choisissez une option",
    "skin_menu_consult": "Voir le skin actuel", "skin_menu_random": "Nouveau skin aléatoire",
    "skin_menu_route": "Sélectionner par chemin", "skin_current": "{name} : {skin} ({source})",
    "skin_changed": "Skin de {name} changé pour {skin} (reconnexion automatique...)",
    "manage_view": "Voir l'état", "manage_reconnect": "Reconnecter ce bot",
    "manage_change_skin": "Passer à un skin aléatoire", "manage_disconnect": "Déconnecter ce bot",
    "state_label": "État", "skin_label": "Skin", "movement_label": "Mouvement", "position_label": "Position",
    "watch_hint": "Surveillance : Entrée pour revenir au menu (CTRL+C pour quitter)",
    "recent_messages": "Messages récents",
    "input_closed_exit": "Entrée fermée : sortie ordonnée...",
    "bot_reconnected": "{name} se reconnecte...", "bot_disconnected_ok": "{name} déconnecté.",
    "log_login_success": "LOGIN_SUCCESS du serveur", "log_startgame": "StartGame reçu",
    "log_radius": "RequestChunkRadius(5) envoyé",
    "log_spawn": "Bot connecté correctement (dans le monde)",
    "log_connecting": "Connexion au serveur...",
    "log_login_sent": "Session démarrée (protocole {proto})",
    "log_command_sent": "Commande envoyée : {cmd}",
    "log_messages_completed": "Messages terminés : {n} fois",
    "log_times_zero": "Fois à dire = 0 : le message personnalisé ne sera pas envoyé",
    "log_auth_switch": "Le serveur demande l'autre commande d'auth ; envoyé : {cmd}",
    "failed_prefix": "ÉCHOUÉ", "move_target_log": "se déplace vers ({x}, {z})",
    "pos_corrected_log": "position corrigée par le serveur",
    "log_respawn": "Bot mort : réapparition au spawn",
    "step_of": "Étape {n} sur {t}", "sum_title": "CONFIGURATION DU SERVEUR",
    "mode_farm": "Bots Farm", "prompt_farm_user": "Ton nom d'utilisateur exact sur le serveur",
    "prompt_farm_material": "Quel matériau veux-tu ?", "prompt_farm_amount": "Quelle quantité ?",
    "farm_material_wood": "Bois de tous les arbres (bûches)",
    "farm_invalid_user": "Nom d'utilisateur invalide : lettres, nombres ou souligné.",
    "farm_invalid_amount": "Quantité invalide : entre un nombre entier supérieur à 0.",
    "mode_pvp": "Bots PvP",
    "prompt_owner": "Ton nom d'utilisateur exact sur le serveur (protégé)",
    "invalid_owner": "Nom d'utilisateur invalide : lettres, nombres ou souligné (max. 20).",
    "sum_owner": "Propriétaire protégé",
    "pvp_title": "========== PANNEAU PVP ==========",
    "pvp_attack_approachers": "Attaquer ceux qui s'approchent",
    "pvp_attack_users": "Attaquer des utilisateurs précis (liste du serveur)",
    "pvp_status": "État PvP",
    "pvp_exit": "Retour / Quitter",
    "pvp_mode_approachers": "Attaquer les approcheurs",
    "pvp_mode_users": "Attaquer les utilisateurs de la liste",
    "pvp_inactive": "inactif",
    "pvp_active_on": "activé",
    "pvp_active_off": "désactivé",
    "pvp_no_players": "Aucun joueur visible sur le serveur.",
    "pvp_select_users": "Sélectionne des utilisateurs par numéro ou nom (séparés par virgule ou espace)",
    "pvp_users_selected": "Cibles sélectionnées : {users}",
    "pvp_owner_protected": "Le propriétaire {name} est protégé et ne peut pas être attaqué.",
    "pvp_no_targets": "aucun",
    "pvp_status_line": "{name}: {state} | mode : {mode} | cibles : {targets} | hp : {hp}",
    "mode_money": "Money",
    "prompt_money_command": "Quelle commande ton serveur utilise-t-il pour payer de l'argent ?",
    "prompt_money_user": "Quel est ton user ?",
    "prompt_money_amount": "Combien d'argent est attribué par défaut ?",
    "prompt_money_count": "Combien de bots ?",
    "invalid_money_command": "Commande invalide : saisis-la sans saut de ligne (max 50 caractères).",
    "invalid_money_user": "Utilisateur invalide : utilise lettres, chiffres ou souligné (max 20).",
    "invalid_money_amount": "Montant invalide : saisis un entier supérieur à 0.",
    "sum_money_command": "Commande de paiement",
    "sum_money_user": "User",
    "sum_money_amount": "Montant par défaut",
    "log_money_sent": "Commande de paiement envoyée : {cmd}",
}


# Script creado por Toki | @Toki-2626 en youtube
def fijar_idioma(code):
    global _current_lang
    if code in STRINGS:
        _current_lang = code
    return _current_lang


# Script creado por Toki | @Toki-2626 en youtube
def traducir(key, **fmt):
    s = STRINGS.get(_current_lang, STRINGS["es"]).get(key)
    if s is None:
        s = STRINGS["es"].get(key, "?" + key + "?")
    return s.format(**fmt) if fmt else s


# Script creado por Toki | @Toki-2626 en youtube
def detectar_idioma():
    candidates = []
    for var in ("LC_ALL", "LANG", "LANGUAGE"):
        v = os.environ.get(var, "")
        if v:
            candidates.append(v.split(":")[0].split(";")[0])
    try:
        loc = locale.getlocale()[0]
        if loc:
            candidates.append(loc)
    except Exception:
        pass
    for cand in candidates:
        code = re.split(r"[_\.\-]", cand.strip())[0].casefold() if cand.strip() else ""
        if code in LANGUAGES:
            return code
    return "es"


# Script creado por Toki | @Toki-2626 en youtube
def elegir_idioma(recordado=None):
    if recordado in LANGUAGES:
        fijar_idioma(recordado)
        return recordado
    detected = detectar_idioma()
    fijar_idioma(detected)
    print(col(traducir("lang_detected", name=LANGUAGES[detected], code=detected), "1;36"))
    while True:
        print("1. %s  2. %s" % (traducir("opt_yes"), traducir("opt_no_other")))
        raw = input(col(traducir("lang_confirm"), "1;36") + ": ").strip()
        if raw in ("", "1"):
            return detected
        if raw == "2":
            break
        print(col(traducir("invalid_option"), "1;31"))
    print(col(traducir("lang_choose_title"), "1;36"))
    codes = list(LANGUAGES.keys())
    for i, code in enumerate(codes, 1):
        print("  %d. %s (%s)" % (i, LANGUAGES[code], code))
    while True:
        raw = input(col(traducir("choose_option"), "1;36") + ": ").strip()
        try:
            idx = int(raw)
        except Exception:
            idx = -1
        if 1 <= idx <= len(codes):
            fijar_idioma(codes[idx - 1])
            return codes[idx - 1]
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def be16(v):
    return struct.pack(">H", v & 0xFFFF)


# Script creado por Toki | @Toki-2626 en youtube
def be32(v):
    return struct.pack(">I", v & 0xFFFFFFFF)


# Script creado por Toki | @Toki-2626 en youtube
def le32(v):
    return struct.pack("<I", v & 0xFFFFFFFF)


# Script creado por Toki | @Toki-2626 en youtube
def belong(v):
    return struct.pack(">q", v)


# Script creado por Toki | @Toki-2626 en youtube
def read_be16(data, off):
    return struct.unpack_from(">H", data, off)[0]


# Script creado por Toki | @Toki-2626 en youtube
def read_be32(data, off):
    return struct.unpack_from(">I", data, off)[0]


# Script creado por Toki | @Toki-2626 en youtube
def read_le32(data, off):
    return struct.unpack_from("<I", data, off)[0]


# Script creado por Toki | @Toki-2626 en youtube
def read_ltriad(data, off):
    return data[off] | (data[off + 1] << 8) | (data[off + 2] << 16)


# Script creado por Toki | @Toki-2626 en youtube
def write_ltriad(v):
    return bytes((v & 0xFF, (v >> 8) & 0xFF, (v >> 16) & 0xFF))


# Script creado por Toki | @Toki-2626 en youtube
def codificar_direccion(ip_str, port):
    out = bytearray(b"\x04")
    for octet in ip_str.split("."):
        out.append((~int(octet)) & 0xFF)
    out += be16(port)
    return bytes(out)


# Script creado por Toki | @Toki-2626 en youtube
def decodificar_direccion(data, off):
    version = data[off]
    off += 1
    if version == 4:
        ip = ".".join(str((~data[off + i]) & 0xFF) for i in range(4))
        off += 4
        port = read_be16(data, off)
        off += 2
        return ip, port, off
    raise ValueError("familia de dirección RakNet no soportada: %d" % version)


# Script creado por Toki | @Toki-2626 en youtube
def leer_texto(data, off):
    ln = read_be16(data, off)
    off += 2
    return data[off:off + ln], off + ln


# Script creado por Toki | @Toki-2626 en youtube
def bytes_texto(raw):
    return be16(len(raw)) + raw


ARMADURAS = {
    298: (0, 1, 1), 302: (0, 1, 3), 314: (0, 1, 2), 306: (0, 2, 4), 310: (0, 3, 5),
    299: (1, 3, 1), 303: (1, 5, 3), 315: (1, 5, 2), 307: (1, 6, 4), 311: (1, 8, 5),
    300: (2, 2, 1), 304: (2, 4, 3), 316: (2, 3, 2), 308: (2, 5, 4), 312: (2, 6, 5),
    301: (3, 1, 1), 305: (3, 1, 3), 317: (3, 1, 2), 309: (3, 2, 4), 313: (3, 3, 5),
}
ARMAS = {
    268: (5, 2), 283: (5, 1), 272: (6, 3), 267: (7, 4), 276: (8, 5),
    271: (4, 2), 286: (4, 1), 275: (5, 3), 258: (6, 4), 279: (7, 5),
}


# Script creado por Toki | @Toki-2626 en youtube
def info_armadura(item_id):
    return ARMADURAS.get(int(item_id)) if item_id else None


# Script creado por Toki | @Toki-2626 en youtube
def mejor_arma(item_id):
    return ARMAS.get(int(item_id)) if item_id else None


# Script creado por Toki | @Toki-2626 en youtube
def calcular_mirada(x, y, z, tx, ty, tz):
    dx = tx - x
    dz = tz - z
    yaw = math.degrees(math.atan2(-dx, dz)) % 360.0
    dist = math.hypot(dx, dz)
    pitch = math.degrees(math.atan2(y - ty, dist)) if dist > 1e-6 else 0.0
    pitch = max(-60.0, min(60.0, pitch))
    return yaw, pitch



# Script creado por Toki | @Toki-2626 en youtube
class Encapsulado:
    __slots__ = ("reliability", "has_split", "message_index", "order_index",
                 "order_channel", "split_count", "split_id", "split_index", "buffer")

    # Script creado por Toki | @Toki-2626 en youtube
    def __init__(self, buffer, reliability=REL_RELIABLE_ORDERED):
        self.buffer = buffer
        self.reliability = reliability
        self.has_split = False
        self.message_index = None
        self.order_index = None
        self.order_channel = 0
        self.split_count = None
        self.split_id = None
        self.split_index = None

    # Script creado por Toki | @Toki-2626 en youtube
    def to_binary(self):
        flags = (self.reliability << 5) | (0x10 if self.has_split else 0)
        out = bytearray()
        out.append(flags)
        out += be16(len(self.buffer) << 3)
        if self.reliability > REL_UNRELIABLE:
            if self.reliability >= REL_RELIABLE and self.reliability != 5:
                out += write_ltriad(self.message_index or 0)
            if self.reliability <= 4 and self.reliability != REL_RELIABLE:
                out += write_ltriad(self.order_index or 0)
                out.append(self.order_channel or 0)
        if self.has_split:
            out += be32(self.split_count)
            out += be16(self.split_id)
            out += be32(self.split_index)
        out += self.buffer
        return bytes(out)


# Script creado por Toki | @Toki-2626 en youtube
def leer_encapsulado(data, off):
    flags = data[off]
    rel = (flags & 0b11100000) >> 5
    has_split = bool(flags & 0x10)
    length = (read_be16(data, off + 1) + 7) // 8
    off += 3
    msg_idx = None
    ord_idx = None
    ord_chan = 0
    if rel > REL_UNRELIABLE:
        if rel >= REL_RELIABLE and rel != 5:
            msg_idx = read_ltriad(data, off)
            off += 3
        if rel <= 4 and rel != REL_RELIABLE:
            ord_idx = read_ltriad(data, off)
            off += 3
            ord_chan = data[off]
            off += 1
    split_count = split_id = split_index = None
    if has_split:
        split_count = read_be32(data, off)
        off += 4
        split_id = read_be16(data, off)
        off += 2
        split_index = read_be32(data, off)
        off += 4
    buf = data[off:off + length]
    return (Encapsulado(buf, rel), msg_idx, ord_idx, ord_chan,
            has_split, split_count, split_id, split_index, off + length)


# Script creado por Toki | @Toki-2626 en youtube
def registros_ack(seqs):
    seqs = sorted(set(seqs))
    payload = bytearray()
    records = 0
    if seqs:
        start = last = seqs[0]
        for current in seqs[1:]:
            diff = current - last
            if diff == 1:
                last = current
            elif diff > 1:
                if start == last:
                    payload.append(1)
                    payload += write_ltriad(start)
                else:
                    payload.append(0)
                    payload += write_ltriad(start)
                    payload += write_ltriad(last)
                records += 1
                start = last = current
        if start == last:
            payload.append(1)
            payload += write_ltriad(start)
        else:
            payload.append(0)
            payload += write_ltriad(start)
            payload += write_ltriad(last)
        records += 1
    return be16(records) + bytes(payload)


# Script creado por Toki | @Toki-2626 en youtube
def leer_acks(data):
    out = []
    if len(data) < 2:
        return out
    count = read_be16(data, 0)
    off = 2
    for _ in range(count):
        if off >= len(data):
            break
        kind = data[off]
        off += 1
        if kind == 0:
            start = read_ltriad(data, off)
            end = read_ltriad(data, off + 3)
            off += 6
            if end - start > 512:
                end = start + 512
            out.extend(range(start, end + 1))
        else:
            out.append(read_ltriad(data, off))
            off += 3
    return out



# Script creado por Toki | @Toki-2626 en youtube
def _b64url(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


# Script creado por Toki | @Toki-2626 en youtube
def _b64url_decode(texto):
    faltan = (-len(texto)) % 4
    return base64.urlsafe_b64decode((texto + "=" * faltan).encode("ascii"))


_ES384_P = 0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffeffffffff0000000000000000ffffffff
_ES384_A = _ES384_P - 3
_ES384_N = 0xffffffffffffffffffffffffffffffffffffffffffffffffc7634d81f4372ddf581a0db248b0a77aecec196accc52973
_ES384_GX = 0xaa87ca22be8b05378eb1c71ef320ad746e1d3b628ba79b9859f741e082542a385502f25dbf55296c3a545e3872760ab7
_ES384_GY = 0x3617de4a96262c6f5d9e98bf9292dc29f8f41dbd289a147ce9da3113b5f0b8c00a60b1ce1d7e819d7a431d7c90ea0e5f
_ES384_G = (_ES384_GX, _ES384_GY)
_ES384_SPKI = bytes.fromhex("3076301006072a8648ce3d020106052b8104002203620004")


# Script creado por Toki | @Toki-2626 en youtube
def _es384_doble(punto):
    x1, y1, z1 = punto
    if z1 == 0 or y1 == 0:
        return (0, 1, 0)
    delta = z1 * z1 % _ES384_P
    gamma = y1 * y1 % _ES384_P
    beta = x1 * gamma % _ES384_P
    alpha = 3 * (x1 - delta) * (x1 + delta) % _ES384_P
    x3 = (alpha * alpha - 8 * beta) % _ES384_P
    z3 = 2 * y1 * z1 % _ES384_P
    y3 = (alpha * (4 * beta - x3) - 8 * gamma * gamma) % _ES384_P
    return (x3, y3, z3)


# Script creado por Toki | @Toki-2626 en youtube
def _es384_suma(p1, p2):
    if p1[2] == 0:
        return p2
    if p2[2] == 0:
        return p1
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    z1z1 = z1 * z1 % _ES384_P
    z2z2 = z2 * z2 % _ES384_P
    u1 = x1 * z2z2 % _ES384_P
    u2 = x2 * z1z1 % _ES384_P
    s1 = y1 * z2 * z2z2 % _ES384_P
    s2 = y2 * z1 * z1z1 % _ES384_P
    if u1 == u2:
        if s1 != s2:
            return (0, 1, 0)
        return _es384_doble(p1)
    h = (u2 - u1) % _ES384_P
    r = (s2 - s1) % _ES384_P
    h2 = h * h % _ES384_P
    h3 = h2 * h % _ES384_P
    x3 = (r * r - h3 - 2 * u1 * h2) % _ES384_P
    y3 = (r * (u1 * h2 - x3) - s1 * h3) % _ES384_P
    z3 = h * z1 * z2 % _ES384_P
    return (x3, y3, z3)


# Script creado por Toki | @Toki-2626 en youtube
def _es384_multiplicar(k, punto):
    if punto is None:
        return None
    resultado = (0, 1, 0)
    actual = (punto[0], punto[1], 1)
    while k:
        if k & 1:
            resultado = _es384_suma(resultado, actual)
        actual = _es384_doble(actual)
        k >>= 1
    if resultado[2] == 0:
        return None
    inv_z = pow(resultado[2], _ES384_P - 2, _ES384_P)
    inv_z2 = inv_z * inv_z % _ES384_P
    return (resultado[0] * inv_z2 % _ES384_P,
            resultado[1] * inv_z2 * inv_z % _ES384_P)


# Script creado por Toki | @Toki-2626 en youtube
def _es384_sumar_afines(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    suma = _es384_suma((p1[0], p1[1], 1), (p2[0], p2[1], 1))
    if suma[2] == 0:
        return None
    inv_z = pow(suma[2], _ES384_P - 2, _ES384_P)
    inv_z2 = inv_z * inv_z % _ES384_P
    return (suma[0] * inv_z2 % _ES384_P, suma[1] * inv_z2 * inv_z % _ES384_P)


# Script creado por Toki | @Toki-2626 en youtube
def _generar_clave_es384():
    privada = secrets.randbelow(_ES384_N - 1) + 1
    x, y = _es384_multiplicar(privada, _ES384_G)
    publica = _ES384_SPKI + x.to_bytes(48, "big") + y.to_bytes(48, "big")
    return privada, base64.b64encode(publica).decode("ascii").rstrip("=")


# Script creado por Toki | @Toki-2626 en youtube
def _firmar_es384(privada, datos):
    z = int.from_bytes(hashlib.sha384(datos).digest(), "big")
    while True:
        k = secrets.randbelow(_ES384_N - 1) + 1
        x, _y = _es384_multiplicar(k, _ES384_G)
        r = x % _ES384_N
        if r == 0:
            continue
        s = (pow(k, _ES384_N - 2, _ES384_N) * (z + r * privada)) % _ES384_N
        if s == 0:
            continue
        if s > _ES384_N // 2:
            s = _ES384_N - s
        return _b64url(r.to_bytes(48, "big") + s.to_bytes(48, "big"))


# Script creado por Toki | @Toki-2626 en youtube
def _verificar_jwt_es384(token, publica_b64):
    try:
        partes = token.split(".")
        if len(partes) != 3:
            return False
        head_b64, body_b64, sig_b64 = partes
        cabecera = json.loads(_b64url_decode(head_b64).decode("utf-8"))
        if not isinstance(cabecera, dict) or cabecera.get("alg") != "ES384":
            return False
        firma = _b64url_decode(sig_b64)
        publica = base64.b64decode(publica_b64 + "=" * ((-len(publica_b64)) % 4))
        if len(firma) != 96 or len(publica) != 120 or not publica.startswith(_ES384_SPKI):
            return False
        r = int.from_bytes(firma[:48], "big")
        s = int.from_bytes(firma[48:], "big")
        if not (1 <= r < _ES384_N and 1 <= s < _ES384_N):
            return False
        qx = int.from_bytes(publica[24:72], "big")
        qy = int.from_bytes(publica[72:120], "big")
        z = int.from_bytes(hashlib.sha384((head_b64 + "." + body_b64).encode("ascii")).digest(), "big")
        w = pow(s, _ES384_N - 2, _ES384_N)
        u1 = z * w % _ES384_N
        u2 = r * w % _ES384_N
        punto = _es384_sumar_afines(_es384_multiplicar(u1, _ES384_G),
                                    _es384_multiplicar(u2, (qx, qy)))
        return punto is not None and punto[0] % _ES384_N == r
    except Exception:
        return False


# Script creado por Toki | @Toki-2626 en youtube
def _jwt(payload_dict, clave_privada=None, clave_publica=None):
    if clave_privada is None:
        clave_privada, clave_publica = _generar_clave_es384()
    header = {"alg": "ES384"}
    head = _b64url(json.dumps(header, separators=(",", ":")).encode("utf-8"))
    body = _b64url(json.dumps(payload_dict, separators=(",", ":"),
                               ensure_ascii=False).encode("utf-8"))
    sig = _firmar_es384(clave_privada, (head + "." + body).encode("ascii"))
    return head + "." + body + "." + sig


# Script creado por Toki | @Toki-2626 en youtube
def build_login_packet(username, client_uuid, client_random_id, server_address, skin_rgba):
    ahora = int(time.time())
    clave_privada, clave_publica = _generar_clave_es384()
    chain_token = _jwt({
        "extraData": {"displayName": username, "identity": client_uuid, "XUID": ""},
        "identityPublicKey": clave_publica,
        "nbf": ahora - 60,
        "exp": ahora + 3600,
    }, clave_privada, clave_publica)
    chain_json = json.dumps({"chain": [chain_token]}, separators=(",", ":")).encode("utf-8")
    skin_token = _jwt({
        "ServerAddress": server_address,
        "ClientRandomId": client_random_id,
        "SkinId": "Steve",
        "SkinData": base64.b64encode(skin_rgba).decode("ascii"),
        "CapeData": "",
        "nbf": ahora - 60,
        "exp": ahora + 3600,
    }, clave_privada, clave_publica)
    if not (_verificar_jwt_es384(chain_token, clave_publica)
            and _verificar_jwt_es384(skin_token, clave_publica)):
        raise ValueError("firma ES384 inválida")
    skin_raw = skin_token.encode("utf-8")
    inner = le32(len(chain_json)) + chain_json + le32(len(skin_raw)) + skin_raw
    compressed = zlib.compress(inner)
    return bytes((PID_LOGIN,)) + be32(MC_PROTOCOL) + be32(len(compressed)) + compressed


# Script creado por Toki | @Toki-2626 en youtube
def build_text_chat(source, message):
    return (bytes((PID_TEXT, TEXT_TYPE_CHAT))
            + bytes_texto(source.encode("utf-8"))
            + bytes_texto(message.encode("utf-8")))


# Script creado por Toki | @Toki-2626 en youtube
def build_request_chunk_radius(radius):
    return bytes((PID_REQUEST_CHUNK_RADIUS,)) + be32(radius)



STATE_NEW = "NUEVO"
STATE_RAKNET = "CONECTANDO_RAKNET"
STATE_CONNECTED = "CONECTADO_RAKNET"
STATE_LOGIN_SENT = "LOGIN_ENVIADO"
STATE_LOGIN_OK = "LOGIN_ACEPTADO"
STATE_IN_WORLD = "EN_MUNDO"
STATE_SPAWNED = "SPAWNEADO"
STATE_FAILED = "FALLIDO"
STATE_DISCONNECTED = "DESCONECTADO"


# Script creado por Toki | @Toki-2626 en youtube
SKINS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skins")


# Script creado por Toki | @Toki-2626 en youtube
def _rellenar(buf, w, x0, y0, ww, hh, color):
    for yy in range(y0, min(y0 + hh, 32)):
        for xx in range(x0, min(x0 + ww, w)):
            i = (yy * w + xx) * 4
            buf[i:i + 4] = bytes(color)


# Script creado por Toki | @Toki-2626 en youtube
def crear_skin(kind, rng=None):
    rng = rng or random
    w = 64
    buf = bytearray(w * 32 * 4)
    if kind == "steve":
        tone, hair, shirt, pants = (198, 150, 100, 255), (59, 42, 26, 255), (0, 166, 166, 255), (64, 64, 200, 255)
        long_hair, name = False, "Steve"
    elif kind == "alex":
        tone, hair, shirt, pants = (232, 188, 143, 255), (216, 114, 32, 255), (46, 139, 87, 255), (120, 74, 40, 255)
        long_hair, name = True, "Alex"
    else:
        tone = rng.choice([(198, 150, 100, 255), (232, 188, 143, 255), (160, 110, 70, 255), (120, 80, 50, 255)])
        hair = rng.choice([(59, 42, 26, 255), (216, 114, 32, 255), (30, 30, 30, 255), (180, 180, 180, 255), (90, 50, 140, 255)])
        shirt = rng.choice([(0, 166, 166, 255), (200, 60, 60, 255), (60, 120, 220, 255), (60, 180, 80, 255), (240, 180, 40, 255)])
        pants = rng.choice([(64, 64, 200, 255), (120, 74, 40, 255), (50, 50, 50, 255), (90, 90, 90, 255)])
        long_hair, name = rng.random() < 0.5, "Aleatoria"
    _rellenar(buf, w, 0, 0, w, 32, tone)
    _rellenar(buf, w, 0, 0, 8, 8, hair)
    _rellenar(buf, w, 8, 8, 8, 2, hair)
    _rellenar(buf, w, 24, 8, 8, 8 if long_hair else 4, hair)
    _rellenar(buf, w, 0, 8, 8, 8 if long_hair else 4, hair)
    _rellenar(buf, w, 16, 8, 8, 8 if long_hair else 4, hair)
    _rellenar(buf, w, 16, 16, 8, 4, shirt)
    _rellenar(buf, w, 24, 16, 8, 4, shirt)
    _rellenar(buf, w, 16, 20, 4, 12, shirt)
    _rellenar(buf, w, 20, 20, 8, 12, shirt)
    _rellenar(buf, w, 28, 20, 4, 12, shirt)
    _rellenar(buf, w, 32, 20, 8, 12, shirt)
    _rellenar(buf, w, 40, 16, 4, 4, shirt)
    _rellenar(buf, w, 40, 20, 4, 4, shirt)
    _rellenar(buf, w, 44, 20, 4, 4, shirt)
    _rellenar(buf, w, 48, 20, 4, 4, shirt)
    _rellenar(buf, w, 52, 20, 4, 4, shirt)
    _rellenar(buf, w, 4, 16, 4, 4, pants)
    _rellenar(buf, w, 8, 16, 4, 4, (60, 60, 60, 255))
    _rellenar(buf, w, 4, 20, 4, 10, pants)
    _rellenar(buf, w, 8, 20, 4, 10, pants)
    _rellenar(buf, w, 12, 20, 4, 10, pants)
    _rellenar(buf, w, 0, 20, 4, 10, pants)
    _rellenar(buf, w, 4, 30, 4, 2, (60, 60, 60, 255))
    _rellenar(buf, w, 8, 30, 4, 2, (60, 60, 60, 255))
    _rellenar(buf, w, 12, 30, 4, 2, (60, 60, 60, 255))
    _rellenar(buf, w, 0, 30, 4, 2, (60, 60, 60, 255))
    _rellenar(buf, w, 10, 11, 1, 1, (255, 255, 255, 255))
    _rellenar(buf, w, 13, 11, 1, 1, (255, 255, 255, 255))
    _rellenar(buf, w, 10, 12, 1, 1, (80, 60, 180, 255))
    _rellenar(buf, w, 13, 12, 1, 1, (80, 60, 180, 255))
    _rellenar(buf, w, 11, 14, 2, 1, (120, 60, 50, 255))
    return bytes(buf), name


# Script creado por Toki | @Toki-2626 en youtube
def _quitar_filtro_png(raw, w, h, bpp, scanline):
    out = bytearray()
    prev = bytearray(scanline)
    pos = 0
    for _y in range(h):
        if pos >= len(raw):
            raise ValueError(traducir("skin_err_decode", err="fin de datos"))
        f = raw[pos]
        pos += 1
        line = bytearray(raw[pos:pos + scanline])
        pos += scanline
        if len(line) < scanline:
            raise ValueError(traducir("skin_err_decode", err="scanline corta"))
        if f == 1:
            for i in range(bpp, scanline):
                line[i] = (line[i] + line[i - bpp]) & 0xFF
        elif f == 2:
            for i in range(scanline):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif f == 3:
            for i in range(scanline):
                a = line[i - bpp] if i >= bpp else 0
                line[i] = (line[i] + ((a + prev[i]) // 2)) & 0xFF
        elif f == 4:
            for i in range(scanline):
                a = line[i - bpp] if i >= bpp else 0
                b = prev[i]
                c = prev[i - bpp] if i >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 0xFF
        elif f != 0:
            raise ValueError(traducir("skin_err_decode", err="filtro PNG %d" % f))
        out += line
        prev = line
    return bytes(out)


# Script creado por Toki | @Toki-2626 en youtube
def decodificar_png(path):
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(traducir("skin_err_decode", err="no es un PNG"))
    w = h = bitdepth = colortype = interlace = None
    plte = []
    trns = []
    idat = bytearray()
    off = 8
    while off + 8 <= len(data):
        ln = struct.unpack_from(">I", data, off)[0]
        typ = data[off + 4:off + 8]
        chunk = data[off + 8:off + 8 + ln]
        if typ == b"IHDR":
            w, h, bitdepth, colortype, _comp, _filt, interlace = struct.unpack_from(">IIBBBBB", chunk, 0)
        elif typ == b"PLTE":
            plte = [tuple(chunk[i:i + 3]) for i in range(0, len(chunk) - 2, 3)]
        elif typ == b"tRNS":
            trns = list(chunk)
        elif typ == b"IDAT":
            idat += chunk
        elif typ == b"IEND":
            break
        off += 12 + ln
    if w is None:
        raise ValueError(traducir("skin_err_decode", err="sin IHDR"))
    if w * h > 512 * 512:
        raise ValueError(traducir("skin_err_big", w=w, h=h))
    if interlace:
        raise ValueError(traducir("skin_err_interlace"))
    channels_map = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
    if colortype not in channels_map or bitdepth not in (1, 2, 4, 8, 16):
        raise ValueError(traducir("skin_err_decode", err="formato PNG no soportado"))
    channels = channels_map[colortype]
    try:
        raw = zlib.decompress(bytes(idat))
    except Exception as exc:
        raise ValueError(traducir("skin_err_decode", err=str(exc)))
    scanline = (w * channels * bitdepth + 7) // 8
    bpp = max(1, (channels * bitdepth + 7) // 8)
    rows = _quitar_filtro_png(raw, w, h, bpp, scanline)
    out = bytearray(w * h * 4)
    for y in range(h):
        base = y * scanline
        for x in range(w):
            if bitdepth == 8:
                o = base + x * channels
                samples = list(rows[o:o + channels])
            elif bitdepth == 16:
                o = base + x * channels * 2
                samples = [rows[o + i * 2] for i in range(channels)]
            else:
                bitpos = y * scanline * 8 + x * bitdepth
                byte = rows[bitpos // 8]
                shift = 8 - bitdepth - (bitpos % 8)
                v = (byte >> shift) & ((1 << bitdepth) - 1)
                maxv = (1 << bitdepth) - 1
                samples = [int(v * 255 / maxv)]
            oi = (y * w + x) * 4
            if colortype == 0:
                g = samples[0]
                out[oi:oi + 4] = bytes((g, g, g, 255))
            elif colortype == 2:
                out[oi:oi + 4] = bytes((samples[0], samples[1], samples[2], 255))
            elif colortype == 3:
                idx = samples[0]
                r, g, b = plte[idx] if idx < len(plte) else (255, 0, 255)
                a = trns[idx] if idx < len(trns) else 255
                out[oi:oi + 4] = bytes((r, g, b, a))
            elif colortype == 4:
                g, a = samples[0], samples[1]
                out[oi:oi + 4] = bytes((g, g, g, a))
            else:
                out[oi:oi + 4] = bytes((samples[0], samples[1], samples[2], samples[3]))
    return w, h, bytes(out)


# Script creado por Toki | @Toki-2626 en youtube
def leer_skin_png(path):
    w, h, px = decodificar_png(path)
    if (w, h) == (64, 32):
        return px
    if (w, h) == (128, 64):
        out = bytearray(64 * 32 * 4)
        for yy in range(32):
            for xx in range(64):
                si = ((yy * 2) * w + xx * 2) * 4
                di = (yy * 64 + xx) * 4
                out[di:di + 4] = px[si:si + 4]
        return bytes(out)
    if (w, h) == (128, 128):
        raise ValueError(traducir("skin_err_modern"))
    raise ValueError(traducir("skin_err_dims", w=w, h=h))


# Script creado por Toki | @Toki-2626 en youtube
def armar_skins():
    pool = []
    for kind in ("steve", "alex"):
        data, name = crear_skin(kind)
        pool.append((data, name, "preset:" + kind))
    data, name = crear_skin("random", random)
    pool.append((data, name, "preset:aleatoria"))
    try:
        os.makedirs(SKINS_DIR, exist_ok=True)
        for fname in sorted(os.listdir(SKINS_DIR)):
            if not fname.lower().endswith(".png"):
                continue
            fpath = os.path.join(SKINS_DIR, fname)
            try:
                pool.append((leer_skin_png(fpath), "Personalizada " + fname, fpath))
            except Exception as exc:
                print("  " + col(traducir("skin_folder_skip", file=fname, err=exc), "1;33"))
    except Exception:
        pass
    return pool


# Script creado por Toki | @Toki-2626 en youtube
STATE_TEXT = {
    "es": {"NUEVO": "nuevo", "CONECTANDO_RAKNET": "conectando", "CONECTADO_RAKNET": "conectado",
           "LOGIN_ENVIADO": "login enviado", "LOGIN_ACEPTADO": "login aceptado",
           "EN_MUNDO": "en el mundo", "SPAWNEADO": "dentro del mundo",
           "FALLIDO": "fallido", "DESCONECTADO": "desconectado"},
    "en": {"NUEVO": "new", "CONECTANDO_RAKNET": "connecting", "CONECTADO_RAKNET": "connected",
           "LOGIN_ENVIADO": "login sent", "LOGIN_ACEPTADO": "login accepted",
           "EN_MUNDO": "in world", "SPAWNEADO": "spawned",
           "FALLIDO": "failed", "DESCONECTADO": "disconnected"},
    "pt": {"NUEVO": "novo", "CONECTANDO_RAKNET": "a ligar", "CONECTADO_RAKNET": "ligado",
           "LOGIN_ENVIADO": "login enviado", "LOGIN_ACEPTADO": "login aceite",
           "EN_MUNDO": "no mundo", "SPAWNEADO": "dentro do mundo",
           "FALLIDO": "falhou", "DESCONECTADO": "desligado"},
    "de": {"NUEVO": "neu", "CONECTANDO_RAKNET": "verbindet", "CONECTADO_RAKNET": "verbunden",
           "LOGIN_ENVIADO": "Login gesendet", "LOGIN_ACEPTADO": "Login akzeptiert",
           "EN_MUNDO": "in der Welt", "SPAWNEADO": "gespawnt",
           "FALLIDO": "fehlgeschlagen", "DESCONECTADO": "getrennt"},
    "fr": {"NUEVO": "nouveau", "CONECTANDO_RAKNET": "connexion", "CONECTADO_RAKNET": "connecté",
           "LOGIN_ENVIADO": "login envoyé", "LOGIN_ACEPTADO": "login accepté",
           "EN_MUNDO": "dans le monde", "SPAWNEADO": "spawned",
           "FALLIDO": "échoué", "DESCONECTADO": "déconnecté"},
}


# Script creado por Toki | @Toki-2626 en youtube
def _texto_estado(estado):
    return STATE_TEXT.get(_current_lang, STATE_TEXT["es"]).get(estado, estado)


# Script creado por Toki | @Toki-2626 en youtube
class LimitadorRed:
    # Script creado por Toki | @Toki-2626 en youtube
    def __init__(self, tasa=40.0, rafaga=8.0, reloj=None, dormir=None):
        self.tasa = float(tasa)
        self.rafaga = float(rafaga)
        self._reloj = reloj or time.monotonic
        self._dormir = dormir or time.sleep
        self._fichas = float(rafaga)
        self._ultimo = float(self._reloj())
        self._lock = threading.Lock()

    # Script creado por Toki | @Toki-2626 en youtube
    def adquirir(self):
        while True:
            with self._lock:
                ahora = float(self._reloj())
                dt = max(0.0, ahora - self._ultimo)
                self._ultimo = ahora
                self._fichas = min(self.rafaga, self._fichas + dt * self.tasa)
                if self._fichas >= 1.0:
                    self._fichas -= 1.0
                    return
                falta = (1.0 - self._fichas) / self.tasa
            self._dormir(min(max(falta, 0.002), 0.05))


_LIMITADORES_RED = {}
_LIMITADORES_LOCK = threading.Lock()
MAX_REENVIOS_LOTE = 4
INTERVALO_MIN_MENSAJE = 0.5


# Script creado por Toki | @Toki-2626 en youtube
def obtener_limitador_red(ip, puerto):
    clave = (str(ip), int(puerto))
    with _LIMITADORES_LOCK:
        lim = _LIMITADORES_RED.get(clave)
        if lim is None:
            lim = LimitadorRed()
            _LIMITADORES_RED[clave] = lim
        return lim


# Script creado por Toki | @Toki-2626 en youtube
class Bot:
    # Script creado por Toki | @Toki-2626 en youtube
    def __init__(self, index, username, server_ip, server_port, server_display,
                 evento_parada, mensaje_personalizado, espera_spawn,
                 veces=1, delay=0.0,
                 comando_auth=REGISTER_COMMAND, al_entrar=None,
                 bytes_skin=None, nombre_skin="Predeterminada",
                 fuente_skin="predeterminada", modo_movimiento="still",
                 es_farm=False, farm_usuario="", farm_cantidad=0,
                 destino_fijo=None, destino_jugador="", modo_normal=False,
                 modo_pvp=False, pvp_owner="", pvp_aliados=None,
                 modo_money=False, comando_pago=""):
        self.index = index
        self.nombre_usuario = username
        self.ip_servidor = server_ip
        self.puerto_servidor = server_port
        self.servidor_mostrado = server_display
        self.evento_parada = evento_parada
        self.mensaje_personalizado = mensaje_personalizado
        self.espera_spawn = espera_spawn
        self.veces = veces
        self.delay = float(delay)

        self._repitiendo = False
        self._restantes = 0
        self._siguiente_envio = 0.0
        self._mensajes_enviados = 0
        self.comando_auth = comando_auth
        self.al_entrar = al_entrar
        self._auth_enviado = None
        self._auth_hasta = 0.0
        self._auth_cuando = 0.0
        self._auth_cambiado = False
        self._autenticado = False
        self._entrada_anotada = False
        self._mensajes_recientes = []
        self._panel_pendientes = []
        self._panel_siguiente = 0.0
        self._candado_panel = threading.Lock()

        self.bytes_skin = bytes_skin if bytes_skin is not None else bytes((200, 160, 120, 255)) * (64 * 32)
        self.nombre_skin = nombre_skin
        self.fuente_skin = fuente_skin
        self.modo_movimiento = modo_movimiento
        self.movimiento_activo = modo_movimiento != "still"
        self.modo_money = bool(modo_money)
        self.comando_pago = comando_pago or ""
        self._pago_enviado = False
        self.modo_normal = bool(modo_normal) or self.modo_money
        self._limitador_red = obtener_limitador_red(server_ip, server_port) if self.modo_normal else None
        self.modo_pvp = bool(modo_pvp)
        self.pvp_owner = pvp_owner or ""
        self._pvp_owner = self.pvp_owner.lower()
        self._pvp_aliados = {str(n).lower() for n in (pvp_aliados or [])}
        self._pvp_activo = False
        self._pvp_modo = "aproximadores"
        self._pvp_objetivos = set()
        self._pvp_objetivo_eid = None
        self._pvp_objetivo_nombre = ""
        self._pvp_siguiente_ataque = 0.0
        self._pvp_ultimo_objetivo = None
        self._pvp_combate_desde = 0.0
        self._pvp_esquiva_dir = 1
        self._pvp_esquiva_hasta = 0.0
        self._pvp_salto_en = 0.0
        self._armadura = [[0, 0, 0] for _ in range(4)]
        self._auto_equipo_pendiente = True
        self._auto_equipo_proximo = 0.0
        self._hp = 20.0
        self._hp_max = 20.0
        self._muerto = False
        self._respawn_intentos = 0
        self._respawn_siguiente = 0.0
        self._respawn_ultimo_envio = 0.0
        self._respawn_desde = 0.0
        self._respawn_pos = None
        self._respawn_confirmado_en = -1e9
        self._lista_jugadores = {}
        self._jugadores_por_uuid = {}
        self._objetivos_muertos = {}
        self._equipo_objetivo_eid = None
        self._equipo_objetivo_desde = 0.0
        self._equipo_ignorados = {}
        self._sprint_activo = False
        self.id_entidad = None
        self.posicion = None
        self.ancla = None
        self.yaw = 0.0
        self.pitch = 0.0
        self._objetivo = None
        self._limite_objetivo = 0.0
        self._siguiente_movimiento = 0.0
        self._primer_paso = True
        self._saltos = 0
        self._ultimo_paso_en = 0.0
        self.es_farm = es_farm
        self.farm_usuario = farm_usuario or ""
        self.farm_cantidad = int(farm_cantidad or 0)
        self._troncos = {}
        self._piedras = ConjuntoBloques()
        self._hojas = ConjuntoBloques()
        self._suelos = {}
        self._jugadores = {}
        self._jugadores_por_eid = {}
        self._farm_fase = "buscar"
        self._farm_bloque = None
        self._farm_stand = None
        self._farm_meta = 0
        self._farm_desde = 0.0
        self._farm_recogidos = {}
        self._farm_descartados = set()
        self._farm_soltando = []
        self._farm_pendiente = None
        self._farm_prog_pos = None
        self._farm_prog_desde = 0.0
        self._farm_prog_intentos = None
        self._items_suelo = {}
        self._farm_item_eid = None
        self._farm_item_ok = False
        self._farm_recogida_paso = 0
        self._farm_recogida_mejor = None
        self._farm_recogida_inicio = 0.0
        self._farm_recolectados_total = {}
        self._inv_espejo = {}
        self._takes_vistos = {}
        self._inv_flotante = {}
        self._flotante_ultimo_intento = 0.0
        self._entidades = {}
        self._gamemode = 0
        self._ajustes_aventura = (0, 0, 0)
        self._captcha_codigo = None
        self._captcha_modo = "codigo"
        self._captcha_responder_en = 0.0
        self._captcha_ultimo = None
        self._captcha_verificado = False
        self._captcha_respondido_en = 0.0
        self._captcha_reenviado = False
        self._auth_reintentos = 0
        self._me_autentique_pendiente = False
        self._farm_hoja_pos = None
        self._farm_hoja_desde = 0.0
        self._farm_obstruccion_max = 2
        self._farm_modo = "automatico"
        self._farm_parcial_estado = ""
        self._farm_parcial_confirmado = False
        self._farm_parcial_intentos = 0
        self._farm_parcial_desde = 0.0
        self._farm_obstruccion_fallos = 0
        self._farm_obstruccion_inicio = 0.0
        self._farm_obstruccion_pos = None
        self._farm_spawn_cuando = 0.0
        self._farm_mina_col = None
        self._farm_mina_obj = None
        self._farm_mina_desde = 0.0
        self._farm_mina_inicio_y = None
        self._farm_mina_rotos = 0
        self._farm_mina_meta = 10
        self._farm_mina_descartadas = set()
        self._farm_salida_cuando = 0.0
        self._farm_salida_pos = None
        self._tierras = ConjuntoBloques()
        self._pisos = {}
        self._aguas = ConjuntoBloques()
        self._peligros = ConjuntoBloques()
        self._otros_solidos = ConjuntoBloques()
        self._errores_parseo = set()
        self._salto_pedido = False
        self._visitadas = {}
        self._metricas = {"saltos": 0, "vuelos": 0}
        self._vuelos_fallidos = {}
        self._camino_modo = ""
        self._vuelo_en_curso = False
        self._farm_drops_eids = {}
        self._farm_drops_aceptados = 0
        self._farm_drops_total = 0
        self._farm_drops_registrados = False
        self._farm_verificar_desde = 0.0
        self._farm_entrega_intentos = 0
        self._farm_dejar_pos = None
        self._loco_estado = "quieto"
        self._velocidad = 0.0
        self._vel_maxima = random.uniform(5.15, 5.40)
        self._aceleracion = random.uniform(6.15, 6.95)
        self._giro_maximo = random.uniform(203.0, 233.0)
        self._fase_variacion = random.uniform(0.0, 6.283)
        self._frecuencia_variacion = random.uniform(0.35, 0.8)
        self._ruta = []
        self._espera_hasta = 0.0
        self._progreso_pos = None
        self._progreso_desde = 0.0
        self._progreso_intentos = None
        self._intentos_movimiento = 0
        self._desvio = None
        self._desvio_hasta = 0.0
        self._loco_corregido = False
        self._destino_fijo = destino_fijo
        self._destino_jugador = destino_jugador or ""
        self._modo_previo = ""
        self._goto_anotado = False
        self._farm_intentos = 0
        self._farm_stands = []
        self._farm_rechazado = False
        self._entrega_desde = 0.0
        self._farm_tpa_cuando = 0.0
        self._salto_en = 0.0
        self._camino_sin_ruta_desde = 0.0
        self._camino = []
        self._camino_meta = None
        self._camino_bloqueos = {}
        self._camino_prog_pos = None
        self._camino_prog_desde = 0.0
        self._camino_prog_intentos = None
        self._inventario = []
        self._recetas = []
        self._slot_equipado = -1
        self._hotbar_mapeo = []
        self._farm_etapa = "madera"
        self._farm_drop_id = BLOCK_LOG
        self._farm_madera_entregada = False
        self._farm_crafteo_pendiente = None
        self._farm_crafteo_desde = 0.0
        self._farm_crafteo_intentos = 0
        self._farm_mesa_pos = None
        self._farm_mesa_ok = False
        self._farm_mesa_desde = 0.0
        self._farm_mesa_intentos = 0
        self._farm_pico_slot = -1
        self._spawn_xz = (128, 128)
        self._candado_envio = threading.Lock()
        self._evento_reinicio = threading.Event()
        self._evento_salida = threading.Event()

        self.estado = STATE_NEW
        self.motivo_fallo = ""
        self.socket = None
        self.id_raknet = random.getrandbits(63)
        self.uuid = str(uuid.uuid4())
        self.id_aleatorio = random.getrandbits(63)
        self.mtu = 1400

        self.seq_envio = 0
        self.siguiente_mensaje = 0
        self.siguiente_orden = 0
        self._siguiente_split = 0
        self.reenvios = {}

        self.ultimo_seq = -1
        self.inicio_ventana = -1
        self.fin_ventana = WINDOW_SIZE
        self.ventana_recibida = set()
        self.cola_acks = []
        self.cola_nacks = []
        self.ultimo_fiable = -1
        self.ventana_fiable = {}
        self.paquetes_partidos = {}
        self.buzon_interno = []

        self.login_ok_el = None
        self.inicio_juego_el = None
        self.momento_spawn = None
        self.auth_enviado = False
        self._auth_espera_hasta = 0.0
        self.radio_enviado = False
        self.chunks_vistos = 0
        self._ultimo_ping = 0.0
        self._ping_inicial = 0
        self._pong_recibido = 0

    # Script creado por Toki | @Toki-2626 en youtube
    def _registrar(self, msg):
        if _ADMIN_QUIET_ACTIVE:
            self._mensajes_recientes.append(msg)
            del self._mensajes_recientes[:-50]
            return
        tag = col("[Bot %d %s]" % (self.index, self.nombre_usuario), "1;36")
        log_line("  %s %s" % (tag, msg))

    # Script creado por Toki | @Toki-2626 en youtube
    def _fallar(self, reason):
        if self.estado not in (STATE_FAILED, STATE_DISCONNECTED):
            self.estado = STATE_FAILED
            self.motivo_fallo = reason
            linea = "[Bot %d %s] %s: %s" % (self.index, self.nombre_usuario, traducir("failed_prefix"), reason)
            if _ADMIN_QUIET_ACTIVE:
                self._mensajes_recientes.append(linea)
                del self._mensajes_recientes[:-50]
                return
            log_line("  " + col(linea, "1;31"))

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_crudo(self, data):
        if self.socket is not None:
            lim = getattr(self, "_limitador_red", None)
            if lim is not None:
                lim.adquirir()
            try:
                self.socket.sendto(data, (self.ip_servidor, self.puerto_servidor))
            except (BlockingIOError, OSError):
                pass

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_datagrama(self, encapsulated_list):
        # Script creado por Toki | @Toki-2626 en youtube
        frame = bytearray()
        frame.append(FRAME_ID)
        frame += write_ltriad(self.seq_envio)
        for enc in encapsulated_list:
            frame += enc.to_binary()
        data = bytes(frame)
        seq = self.seq_envio
        self.seq_envio += 1
        self.reenvios[seq] = [data, time.monotonic(), 0]
        self._enviar_crudo(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_encapsulado(self, buffer, reliability=REL_RELIABLE_ORDERED):
        with self._candado_envio:
            self._enviar_encapsulado_sin_candado(buffer, reliability)

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_encapsulado_sin_candado(self, buffer, reliability=REL_RELIABLE_ORDERED):
        max_size = self.mtu - 60
        fragments = []
        if len(buffer) > max_size:
            pieces = [buffer[i:i + max_size] for i in range(0, len(buffer), max_size)]
            split_id = self._siguiente_split
            self._siguiente_split = (self._siguiente_split + 1) % 65536
            base_msg = self.siguiente_mensaje
            self.siguiente_mensaje += len(pieces)
            base_order = self.siguiente_orden
            if reliability == REL_RELIABLE_ORDERED:
                self.siguiente_orden += 1
            for i, piece in enumerate(pieces):
                enc = Encapsulado(piece, reliability)
                enc.has_split = True
                enc.split_count = len(pieces)
                enc.split_id = split_id
                enc.split_index = i
                if reliability != REL_UNRELIABLE:
                    enc.message_index = base_msg + i
                if reliability == REL_RELIABLE_ORDERED:
                    enc.order_index = base_order
                    enc.order_channel = 0
                fragments.append(enc)
        else:
            enc = Encapsulado(buffer, reliability)
            if reliability != REL_UNRELIABLE:
                enc.message_index = self.siguiente_mensaje
                self.siguiente_mensaje += 1
            if reliability == REL_RELIABLE_ORDERED:
                enc.order_index = self.siguiente_orden
                self.siguiente_orden += 1
                enc.order_channel = 0
            fragments.append(enc)
        for enc in fragments:
            self._enviar_datagrama([enc])

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_paquete(self, packet_bytes):
        with self._candado_envio:
            self._enviar_encapsulado_sin_candado(b"\xfe" + packet_bytes, REL_RELIABLE_ORDERED)

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_acks(self):
        if self.cola_acks:
            seqs = self.cola_acks
            self.cola_acks = []
            self._enviar_crudo(bytes((ID_ACK,)) + registros_ack(seqs))
        if self.cola_nacks:
            seqs = self.cola_nacks
            self.cola_nacks = []
            self._enviar_crudo(bytes((ID_NACK,)) + registros_ack(seqs))

    # Script creado por Toki | @Toki-2626 en youtube
    def _reenviar_viejos(self):
        with self._candado_envio:
            now = self._reloj_actual()
            enviados = 0
            for seq, item in list(self.reenvios.items()):
                if enviados >= MAX_REENVIOS_LOTE:
                    break
                data, sent_at, retries = item
                if now - sent_at >= 3.0:
                    enviados += 1
                    if retries >= 20:
                        item[1] = now
                        item[2] = 0
                        self._enviar_crudo(data)
                        if not getattr(self, "_ack_log_en", 0.0) or now - self._ack_log_en > 30.0:
                            self._ack_log_en = now
                            self._registrar("sin ACK del servidor en datagramas; sigo reintentando")
                    else:
                        item[1] = now
                        item[2] = retries + 1
                        self._enviar_crudo(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _reloj_actual(self):
        reloj = getattr(self, "_reloj", None)
        return reloj.monotonic() if reloj is not None else time.monotonic()

    # Script creado por Toki | @Toki-2626 en youtube
    def _recibir_datagrama(self):
        try:
            data, _addr = self.socket.recvfrom(65536)
            return data
        except socket.timeout:
            return None
        except OSError:
            return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _drenar_datagramas(self, max_n=32):
        procesados = 0
        while procesados < max_n:
            try:
                data, _addr = self.socket.recvfrom(65536)
            except (BlockingIOError, socket.timeout):
                break
            except OSError:
                break
            if not data:
                break
            self._procesar_datagrama(data)
            procesados += 1
        return procesados

    # Script creado por Toki | @Toki-2626 en youtube
    def _procesar_datagrama(self, data):
        if not data:
            return
        pid = data[0]
        if 0x80 <= pid <= 0x8F:
            if len(data) < 4:
                return
            seq = read_ltriad(data, 1)
            if seq < self.inicio_ventana or seq > self.fin_ventana or seq in self.ventana_recibida:
                return
            diff = seq - self.ultimo_seq
            self.cola_acks.append(seq)
            self.ventana_recibida.add(seq)
            if diff != 1:
                for missing in range(self.ultimo_seq + 1, seq):
                    if missing not in self.ventana_recibida:
                        self.cola_nacks.append(missing)
            if diff >= 1:
                self.ultimo_seq = seq
                self.inicio_ventana += diff
                self.fin_ventana += diff
            off = 4
            while off < len(data):
                enc, msg_idx, ord_idx, ord_chan, has_split, scount, sid, sindex, off = \
                    leer_encapsulado(data, off)
                enc.message_index = msg_idx
                enc.order_index = ord_idx
                enc.order_channel = ord_chan
                enc.has_split = has_split
                enc.split_count = scount
                enc.split_id = sid
                enc.split_index = sindex
                self._procesar_encapsulado(enc)
            self.ventana_recibida = {s for s in self.ventana_recibida if s >= self.inicio_ventana}
        elif pid == ID_ACK:
            with self._candado_envio:
                for seq in leer_acks(data[1:]):
                    self.reenvios.pop(seq, None)
        elif pid == ID_NACK:
            with self._candado_envio:
                for seq in leer_acks(data[1:]):
                    item = self.reenvios.pop(seq, None)
                    if item is not None:
                        self._enviar_crudo(item[0])
                        self.reenvios[seq] = [item[0], time.monotonic(), item[2] + 1]
        else:
            self._procesar_sin_conexion(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _procesar_sin_conexion(self, data):
        if self.estado == STATE_CONNECTED or self.estado in (STATE_LOGIN_SENT, STATE_LOGIN_OK,
                                                            STATE_IN_WORLD, STATE_SPAWNED):
            return
        self.buzon_interno.append(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _procesar_encapsulado(self, enc):
        if enc.reliability != REL_UNRELIABLE and enc.message_index is not None:
            idx = enc.message_index
            if idx <= self.ultimo_fiable:
                return
            expected = self.ultimo_fiable + 1
            if idx != expected:
                if idx <= self.ultimo_fiable + 4096 and len(self.ventana_fiable) < 4096:
                    self.ventana_fiable[idx] = enc
                return
            self.ultimo_fiable = idx
            self._rutear_encapsulado(enc)
            while (self.ultimo_fiable + 1) in self.ventana_fiable:
                nxt = self.ventana_fiable.pop(self.ultimo_fiable + 1)
                self.ultimo_fiable = nxt.message_index
                self._rutear_encapsulado(nxt)
        else:
            self._rutear_encapsulado(enc)

    # Script creado por Toki | @Toki-2626 en youtube
    def _rutear_encapsulado(self, enc):
        if enc.has_split:
            if enc.split_count is None or enc.split_count >= MAX_SPLIT_SIZE \
                    or enc.split_index >= enc.split_count:
                return
            entry = self.paquetes_partidos.get(enc.split_id)
            if entry is None:
                if len(self.paquetes_partidos) >= 64:
                    return
                entry = [enc.split_count, {}]
                self.paquetes_partidos[enc.split_id] = entry
            entry[1][enc.split_index] = enc.buffer
            if len(entry[1]) == entry[0]:
                full = b"".join(entry[1][i] for i in range(entry[0]))
                del self.paquetes_partidos[enc.split_id]
                self._rutear_buffer(full)
            return
        self._rutear_buffer(enc.buffer)

    # Script creado por Toki | @Toki-2626 en youtube
    def _rutear_buffer(self, buffer):
        if not buffer:
            return
        first = buffer[0]
        connected = self.estado in (STATE_CONNECTED, STATE_LOGIN_SENT, STATE_LOGIN_OK,
                                   STATE_IN_WORLD, STATE_SPAWNED)
        if first < 0x80:
            if first == ID_SERVER_HANDSHAKE:
                self._pong_recibido = self._leer_handshake(buffer)
                self.buzon_interno.append(buffer)
            elif first == ID_PING and connected:
                if len(buffer) >= 9:
                    ping_id = struct.unpack_from(">q", buffer, 1)[0]
                    self._enviar_encapsulado(bytes((ID_PONG,)) + belong(ping_id), REL_UNRELIABLE)
            return
        if not connected:
            self.buzon_interno.append(buffer)
            return
        self._handle_mc_buffer(buffer)

    # Script creado por Toki | @Toki-2626 en youtube
    def _leer_handshake(self, buffer):
        try:
            off = 1
            _ip, _port, off = decodificar_direccion(buffer, off)
            off += 2
            for _ in range(10):
                _ip, _port, off = decodificar_direccion(buffer, off)
            _send_ping = struct.unpack_from(">q", buffer, off)[0]
            off += 8
            send_pong = struct.unpack_from(">q", buffer, off)[0]
            return send_pong
        except Exception:
            return 0

    # Script creado por Toki | @Toki-2626 en youtube
    def _limpiar_movimiento(self):
        self._objetivo = None
        self._limite_objetivo = 0.0
        self._primer_paso = True
        self._saltos = 0
        self._salto_pedido = False
        self._salto_en = time.monotonic()
        self._ruta = []
        self._loco_estado = "quieto"
        self._velocidad = 0.0
        self._espera_hasta = 0.0
        self._sprint_activo = False
        self._impulso = None
        self._progreso_pos = None
        self._progreso_desde = 0.0
        self._progreso_intentos = None
        self._intentos_movimiento = 0
        self._desvio = None
        self._desvio_hasta = 0.0
        self._loco_corregido = False
        self._goto_anotado = False
        self._camino = []
        self._camino_meta = None
        self._camino_bloqueos = {}
        self._camino_prog_pos = None
        self._camino_prog_desde = 0.0
        self._camino_prog_intentos = None
        self._camino_sin_ruta_desde = 0.0
        self._camino_modo = ""
        self._vuelo_en_curso = False
        self._farm_prog_pos = None
        self._farm_prog_desde = 0.0
        self._farm_prog_intentos = None

    # Script creado por Toki | @Toki-2626 en youtube
    def _limpiar_farm_transitorio(self):
        self._farm_fase = "buscar"
        self._farm_bloque = None
        self._farm_meta = 0
        self._farm_stand = None
        self._farm_stands = []
        self._farm_pendiente = None
        self._farm_desde = 0.0
        self._farm_item_eid = None
        self._farm_item_ok = False
        self._farm_recogida_paso = 0
        self._farm_recogida_mejor = None
        self._farm_recogida_inicio = 0.0
        self._farm_soltando = []
        self._farm_hoja_pos = None
        self._farm_hoja_desde = 0.0
        self._farm_hoja_fabricada = False
        self._farm_obstruccion_fallos = 0
        self._farm_obstruccion_inicio = 0.0
        self._farm_obstruccion_pos = None
        self._farm_spawn_cuando = 0.0
        self._farm_mina_col = None
        self._farm_mina_obj = None
        self._farm_mina_desde = 0.0
        self._farm_mina_inicio_y = None
        self._farm_mina_rotos = 0
        self._farm_salida_cuando = 0.0
        self._farm_salida_pos = None
        self._farm_drops_eids = {}
        self._farm_drops_aceptados = 0
        self._farm_drops_total = 0
        self._farm_drops_registrados = False
        self._farm_verificar_desde = 0.0
        self._farm_entrega_intentos = 0
        self._farm_dejar_pos = None
        self._farm_parcial_estado = ""
        self._farm_parcial_intentos = 0
        self._farm_parcial_desde = 0.0
        self._farm_intentos = 0
        self._farm_rechazado = False
        self._entrega_desde = 0.0
        self._farm_tpa_cuando = 0.0
        self._farm_crafteo_pendiente = None
        self._farm_crafteo_desde = 0.0
        self._farm_crafteo_intentos = 0
        self._farm_mesa_pos = None
        self._farm_mesa_ok = False
        self._farm_mesa_desde = 0.0
        self._farm_mesa_intentos = 0
        self._farm_pico_slot = -1

    # Script creado por Toki | @Toki-2626 en youtube
    def _descartar_bloque_farm_actual(self):
        if self._farm_bloque is None:
            return
        bx0, _by0, bz0 = self._farm_bloque
        for pos in list(self._troncos):
            if pos[0] == bx0 and pos[2] == bz0:
                self._farm_descartados.add(pos)
        self._farm_descartados.add(self._farm_bloque)

    # Script creado por Toki | @Toki-2626 en youtube
    def _marcar_muerto(self):
        if self._muerto:
            return
        self._muerto = True
        self._hp = 0.0
        self._respawn_intentos = 0
        self._respawn_siguiente = 0.0
        self._respawn_ultimo_envio = 0.0
        self._respawn_desde = time.monotonic()
        self._descartar_bloque_farm_actual()
        self._limpiar_movimiento()
        self._limpiar_farm_transitorio()
        self._pvp_objetivo_eid = None
        self._pvp_objetivo_nombre = ""
        self._pvp_siguiente_ataque = 0.0
        self._pvp_combate_desde = 0.0
        self._pvp_esquiva_hasta = 0.0
        self._pvp_ultimo_objetivo = None
        self._equipo_objetivo_eid = None
        self._equipo_objetivo_desde = 0.0
        self._registrar(traducir("log_respawn"))

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_respawn(self, ahora=None, coords=None):
        if coords is None:
            coords = self._respawn_pos or self.ancla or self.posicion
        if coords is None:
            return False
        rx, ry, rz = coords
        accion = (bytes((PID_PLAYER_ACTION,)) + belong(self.id_entidad or 0)
                  + struct.pack(">iiiii", ACTION_SPAWN_SAME_DIMENSION, int(rx), int(ry), int(rz), 0))
        self._enviar_paquete(accion)
        if ahora is None:
            ahora = time.monotonic()
        self._respawn_ultimo_envio = ahora
        self._respawn_siguiente = ahora + RESPAWN_INTERVALO
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _respawn_tick(self):
        if not self._muerto:
            return False
        if self.estado != STATE_SPAWNED or self.posicion is None:
            return False
        ahora = time.monotonic()
        if self._respawn_intentos == 0 or ahora >= self._respawn_siguiente:
            if self._respawn_intentos < RESPAWN_MAX_INTENTOS:
                if self._enviar_respawn(ahora):
                    self._respawn_intentos += 1
            else:
                self._finalizar_respawn()
                return False
        return self._muerto

    # Script creado por Toki | @Toki-2626 en youtube
    def _finalizar_respawn(self):
        self._descartar_bloque_farm_actual()
        self._limpiar_movimiento()
        self._limpiar_farm_transitorio()
        if self.posicion is not None:
            self.ancla = self.posicion
        self._farm_recogidos = {}
        self._farm_recolectados_total = {}
        self._muerto = False
        self._respawn_intentos = 0
        self._respawn_siguiente = 0.0
        self._respawn_ultimo_envio = 0.0
        self._respawn_desde = 0.0
        self._respawn_pos = None
        self._respawn_confirmado_en = time.monotonic()
        self._hp = max(self._hp, self._hp_max)
        self._pvp_objetivo_eid = None
        self._pvp_objetivo_nombre = ""
        self._pvp_siguiente_ataque = 0.0
        self._pvp_combate_desde = 0.0
        self._pvp_esquiva_hasta = 0.0
        self._pvp_ultimo_objetivo = None
        self._equipo_objetivo_eid = None
        self._equipo_objetivo_desde = 0.0
        self._auto_equipo_pendiente = True
        self._auto_equipo_proximo = 0.0
        self._objetivos_muertos.clear()
        self._inventario = [[0, 0, 0] for _ in range(36)]
        self._inv_espejo = {}
        self._takes_vistos = {}
        self._inv_flotante = {}
        self._hotbar_mapeo = []
        self._slot_equipado = -1
        self._armadura = [[0, 0, 0] for _ in range(4)]

    # Script creado por Toki | @Toki-2626 en youtube
    def _handle_mc_buffer(self, buffer):
        if buffer and buffer[0] == 0xFE:
            buffer = buffer[1:]
        if not buffer:
            return
        pid = buffer[0]
        if pid == PID_BATCH:
            if len(buffer) < 5:
                return
            size = read_be32(buffer, 1)
            try:
                raw = zlib.decompress(buffer[5:5 + size])
            except zlib.error:
                return
            off = 0
            while off + 4 <= len(raw):
                ln = read_be32(raw, off)
                off += 4
                if ln <= 0 or off + ln > len(raw):
                    break
                self._procesar_paquete(raw[off:off + ln])
                off += ln
        else:
            self._procesar_paquete(buffer)

    # Script creado por Toki | @Toki-2626 en youtube
    def _leer_slot(self, data, off):
        sid = struct.unpack_from(">h", data, off)[0]
        off += 2
        if sid <= 0:
            return (0, 0, 0, off)
        cnt = data[off]
        off += 1
        meta = struct.unpack_from(">H", data, off)[0]
        off += 2
        nbtlen = struct.unpack_from("<h", data, off)[0]
        off += 2
        if nbtlen > 0:
            off += nbtlen
        return (sid, cnt, meta, off)

    # Script creado por Toki | @Toki-2626 en youtube
    def _procesar_paquete(self, packet):
        if not packet:
            return
        pid = packet[0]
        body = packet[1:]
        if pid == PID_PLAY_STATUS:
            if len(body) < 4:
                return
            status = struct.unpack_from(">i", body, 0)[0]
            if status == PLAY_STATUS_LOGIN_SUCCESS:
                if self.login_ok_el is None:
                    self.estado = STATE_LOGIN_OK
                    self.login_ok_el = time.monotonic()
                    self._registrar(traducir("log_login_success"))
            elif status == PLAY_STATUS_LOGIN_FAILED_CLIENT:
                self._fallar("LOGIN_FAILED_CLIENT (protocolo cliente rechazado; se envió %d)" % MC_PROTOCOL)
            elif status == PLAY_STATUS_LOGIN_FAILED_SERVER:
                self._fallar("LOGIN_FAILED_SERVER (servidor obsoleto para este cliente)")
            elif status == PLAY_STATUS_PLAYER_SPAWN:
                if self.estado != STATE_SPAWNED:
                    self.estado = STATE_SPAWNED
                    self.momento_spawn = time.monotonic()
                    self._auth_espera_hasta = self.momento_spawn + CAPTCHA_ESPERA_PROMPT
                    self._salto_pedido = False
                    self._saltos = 0
                    self._salto_en = self.momento_spawn
                    self._farm_prog_pos = None
                    self._farm_prog_desde = 0.0
                    self._farm_prog_intentos = None
                    self._camino_prog_pos = None
                    self._camino_prog_desde = 0.0
                    self._camino_prog_intentos = None
                    self._progreso_pos = None
                    self._progreso_desde = 0.0
                    self._progreso_intentos = None
                    self._registrar(traducir("log_spawn"))
                    self._enviar_auth_y_mensaje()
            return
        if pid == PID_START_GAME:
            if self.estado in (STATE_LOGIN_OK, STATE_CONNECTED, STATE_LOGIN_SENT):
                self.estado = STATE_IN_WORLD
                self.inicio_juego_el = time.monotonic()
                try:
                    self.id_entidad = struct.unpack_from(">q", body, 4 + 1 + 4 + 4)[0]
                    sx, sy, sz = struct.unpack_from(">iii", body, 13 + 8)
                    px, py, pz = struct.unpack_from(">fff", body, 13 + 8 + 12)
                    self.posicion = (px, py, pz)
                    self.ancla = (px, py, pz)
                    self._spawn_xz = (sx, sz)
                    self._registrar("%s eid=%s spawn=(%s,%s,%s)" % (traducir("log_startgame"), self.id_entidad, sx, sy, sz))
                except Exception:
                    self._registrar(traducir("log_startgame"))
                if not self.radio_enviado:
                    self.radio_enviado = True
                    self._enviar_paquete(build_request_chunk_radius(5))
                    self._registrar(traducir("log_radius"))
            return
        if pid == PID_ADD_PLAYER:
            try:
                raw_user, off = leer_texto(body, 16)
                eid_j = struct.unpack_from(">q", body, off)[0]
                jx, jy, jz = struct.unpack_from(">fff", body, off + 8)
                nombre_j = raw_user.decode("utf-8", "replace")
                clave = nombre_j.lower()
                # Kyoto (Human::spawnTo) envia en AddPlayerPacket la Y de los pies,
                # mientras que MovePlayerPacket (Player::sendPosition) envia la Y
                # de los ojos (+ eyeHeight). No restar ALTURA_OJOS aqui.
                self._jugadores[clave] = [eid_j, jx, jy, jz, time.monotonic()]
                self._jugadores_por_eid[eid_j] = clave
                self._entidades[eid_j] = {"tipo": "jugador", "nombre": nombre_j, "pos": [jx, jy, jz]}
                self._objetivos_muertos.pop(eid_j, None)
                self._lista_jugadores[clave] = nombre_j
                self._registrar("Jugador visto: %s eid=%d" % (nombre_j, eid_j))
            except Exception as exc_e:
                self._registrar_error_parseo(pid, exc_e)
            return
        if pid == PID_RESPAWN:
            try:
                rx, ry, rz = struct.unpack_from(">fff", body, 0)
            except Exception:
                return
            self._respawn_pos = (rx, ry, rz)
            if not self._muerto:
                self._marcar_muerto()
            self.posicion = (rx, ry, rz)
            self.ancla = (rx, ry, rz)
            ahora_r = time.monotonic()
            if not (self._respawn_intentos > 0 and ahora_r - self._respawn_ultimo_envio < 0.35):
                self._enviar_respawn(ahora_r, (rx, ry, rz))
            self._finalizar_respawn()
            return
        if pid == PID_MOVE_PLAYER:
            try:
                eid = struct.unpack_from(">q", body, 0)[0]
                mx, my, mz = struct.unpack_from(">fff", body, 8)
                myaw = struct.unpack_from(">f", body, 20)[0]
                mmode = body[32]
                if eid == 0 or (mmode == 1 and self.id_entidad is not None and eid == self.id_entidad):
                    if eid != 0:
                        self.id_entidad = eid
                    if self.posicion is not None:
                        dist = math.hypot(mx - self.posicion[0], mz - self.posicion[2])
                        if dist > 1.0:
                            self._objetivo = None
                            self._camino = []
                            self._primer_paso = True
                            self._salto_pedido = False
                            self._saltos = 0
                            self._salto_en = time.monotonic()
                            self._farm_prog_pos = None
                            self._farm_prog_desde = 0.0
                            self._farm_prog_intentos = None
                            self._camino_prog_pos = None
                            self._camino_prog_desde = 0.0
                            self._camino_prog_intentos = None
                            self._progreso_pos = None
                            self._progreso_desde = 0.0
                            self._progreso_intentos = None
                            self._velocidad = min(self._velocidad, 1.1)
                            self._loco_corregido = True
                        if mmode == 1 and dist > 3.0:
                            self._registrar(traducir("pos_corrected_log"))
                    self.posicion = (mx, my - ALTURA_OJOS, mz)
                    self.yaw = myaw
                    try:
                        self.pitch = struct.unpack_from(">f", body, 28)[0]
                    except Exception:
                        pass
                    if self.ancla is None:
                        self.ancla = (mx, my, mz)
                    if self._muerto and self._respawn_intentos > 0:
                        confirmar = (mmode == 1)
                        if not confirmar and self._respawn_pos is not None:
                            confirmar = math.hypot(mx - self._respawn_pos[0], mz - self._respawn_pos[2]) <= 3.0
                        if confirmar:
                            self._finalizar_respawn()
                else:
                    clave = self._jugadores_por_eid.get(eid)
                    if clave is not None and clave in self._jugadores:
                        self._jugadores[clave] = [eid, mx, my - ALTURA_OJOS, mz, time.monotonic()]
            except Exception:
                pass
            return
        if pid == PID_DISCONNECT:
            try:
                raw, _ = leer_texto(body, 0)
                reason = raw.decode("utf-8", "replace")
            except Exception:
                reason = "(sin motivo legible)"
            self._fallar("Disconnect: " + reason)
            return
        if pid == PID_TEXT:
            self._mostrar_chat(body)
            return
        if pid == PID_ADD_ITEM_ENTITY:
            try:
                eid_i = struct.unpack_from(">q", body, 0)[0]
                sid, cnt, meta_i, off_i = self._leer_slot(body, 8)
                ix, iy, iz = struct.unpack_from(">fff", body, off_i)
                self._items_suelo[eid_i] = [ix, iy, iz, sid, meta_i, cnt]
                self._entidades[eid_i] = {"tipo": "item", "pos": [ix, iy, iz]}
                if self.es_farm and self._farm_fase in ("entregar", "verificar_entrega") and self.posicion is not None and sid == self._farm_drop_id and math.hypot(ix - self.posicion[0], iz - self.posicion[2]) <= 3.5:
                    self._farm_drops_eids[eid_i] = [sid, meta_i, cnt]
                    self._farm_drops_registrados = True
                if self.es_farm and self._farm_fase in ("romper", "confirmar") and sid == self._farm_drop_id and self._farm_bloque is not None:
                    bx_i2, by_i2, bz_i2 = self._farm_bloque
                    if math.hypot(ix - (bx_i2 + 0.5), iz - (bz_i2 + 0.5)) <= 10.0 and abs(iy - by_i2) <= 6.0:
                        self._registrar("Farm: tronco roto en %s, a recogerlo" % ((bx_i2, by_i2, bz_i2),))
                        self._farm_pendiente = None
                        self._farm_item_eid = eid_i
                        self._farm_item_ok = False
                        self._farm_recogida_paso = 0
                        self._farm_recogida_mejor = None
                        self._farm_recogida_inicio = time.monotonic()
                        self._farm_obstruccion_fallos = 0
                        self._farm_fase = "recoger"
                        self._farm_desde = time.monotonic()
                        self._farm_prog_desde = 0.0
                if self.es_farm and self._farm_fase == "recoger" and self._farm_item_eid is None and sid == self._farm_drop_id and self._farm_bloque is not None:
                    bx_i, by_i, bz_i = self._farm_bloque
                    if math.hypot(ix - (bx_i + 0.5), iz - (bz_i + 0.5)) <= 10.0 and abs(iy - by_i) <= 6.0:
                        self._farm_item_eid = eid_i
            except Exception:
                pass
            return
        if pid == PID_TAKE_ITEM_ENTITY:
            try:
                item_eid, objetivo_eid = struct.unpack_from(">qq", body, 0)
                datos_espejo = self._items_suelo.get(item_eid)
                if (objetivo_eid == self.id_entidad or objetivo_eid == 0) and datos_espejo is not None:
                    self._auto_equipo_pendiente = True
                    if not hasattr(self, "_inv_espejo"):
                        self._inv_espejo = {}
                    if not hasattr(self, "_takes_vistos"):
                        self._takes_vistos = {}
                    ahora_tk = time.monotonic()
                    ya_visto_tk = ahora_tk - self._takes_vistos.get(item_eid, -100.0) < 2.0
                    self._takes_vistos[item_eid] = ahora_tk
                    if not ya_visto_tk:
                        clave_e = (datos_espejo[3], datos_espejo[4])
                        self._inv_espejo[clave_e] = self._inv_espejo.get(clave_e, 0) + datos_espejo[5]
                        self._mover_flotante_a_principal()
                self._items_suelo.pop(item_eid, None)
                if item_eid in self._farm_drops_eids:
                    datos_drop = self._farm_drops_eids.pop(item_eid)
                    if objetivo_eid not in (self.id_entidad, 0):
                        self._farm_drops_aceptados += datos_drop[2]
                if self.es_farm and item_eid == self._farm_item_eid:
                    if objetivo_eid == self.id_entidad or objetivo_eid == 0:
                        self._farm_item_ok = True
            except Exception:
                pass
            return
        if pid == PID_SET_ENTITY_MOTION:
            try:
                pares_mo = []
                off_mo = 0
                while off_mo + 20 <= len(body):
                    eid_mo, vx_mo, vy_mo, vz_mo = struct.unpack_from(">qfff", body, off_mo)
                    pares_mo.append((eid_mo, vx_mo, vy_mo, vz_mo))
                    off_mo += 20
                if len(body) >= 24 and not any(e == self.id_entidad for e, _x, _y, _z in pares_mo):
                    cuenta_mo = struct.unpack_from(">i", body, 0)[0]
                    if 0 < cuenta_mo <= 64 and 4 + cuenta_mo * 20 <= len(body):
                        pares_mo = []
                        off_mo = 4
                        while off_mo + 20 <= len(body) and len(pares_mo) < cuenta_mo:
                            pares_mo.append(struct.unpack_from(">qfff", body, off_mo))
                            off_mo += 20
                if os.environ.get("MCBOT_DEBUG"):
                    self._registrar("Movimiento neto: eids=%s propio=%s" % ([p[0] for p in pares_mo], self.id_entidad in [p[0] for p in pares_mo] or 0 in [p[0] for p in pares_mo]))
                for eid_mo, vx_mo, vy_mo, vz_mo in pares_mo:
                    if eid_mo == self.id_entidad or eid_mo == 0:
                        self._impulso = (vx_mo, vy_mo, vz_mo)
                        if abs(vx_mo) > 0.05 or abs(vz_mo) > 0.05:
                            self._registrar("Impacto recibido: empuje (%.2f, %.2f, %.2f)" % (vx_mo, vy_mo, vz_mo))
            except Exception:
                pass
            return
        if pid == PID_SET_PLAYER_GAMETYPE:
            try:
                gm = struct.unpack_from(">i", body, 0)[0]
                if gm != self._gamemode:
                    self._gamemode = gm
                    nombres_gm = {0: "SUPERVIVENCIA", 1: "CREATIVO", 2: "AVENTURA", 3: "ESPECTADOR"}
                    self._registrar("Gamemode del servidor: %s (%d)" % (nombres_gm.get(gm, "DESCONOCIDO"), gm))
            except Exception:
                pass
            return
        if pid == PID_ADVENTURE_SETTINGS:
            try:
                if len(body) >= 12:
                    self._ajustes_aventura = struct.unpack_from(">iii", body, 0)
            except Exception:
                pass
            return
        if pid == PID_ADD_ENTITY:
            try:
                eid_ae, tipo_ae = struct.unpack_from(">qi", body, 0)
                ax, ay, az = struct.unpack_from(">fff", body, 12)
                self._entidades[eid_ae] = {"tipo": "mob", "tipo_id": tipo_ae, "pos": [ax, ay, az]}
                self._registrar("Entidad detectada: tipo %d en (%.0f, %.0f, %.0f)" % (tipo_ae, ax, ay, az))
            except Exception:
                pass
            return
        if pid == PID_MOVE_ENTITY:
            try:
                eid_m = struct.unpack_from(">q", body, 0)[0]
                mx_i, my_i, mz_i = struct.unpack_from(">fff", body, 8)
                if eid_m in self._items_suelo:
                    self._items_suelo[eid_m][0] = mx_i
                    self._items_suelo[eid_m][1] = my_i
                    self._items_suelo[eid_m][2] = mz_i
                if eid_m in self._entidades:
                    self._entidades[eid_m]["pos"] = [mx_i, my_i, mz_i]
            except Exception:
                pass
            return
        if pid == PID_REMOVE_ENTITY:
            try:
                eid_r = struct.unpack_from(">q", body, 0)[0]
                self._items_suelo.pop(eid_r, None)
                self._farm_drops_eids.pop(eid_r, None)
                self._entidades.pop(eid_r, None)
                self._objetivos_muertos.pop(eid_r, None)
                if self._equipo_objetivo_eid == eid_r:
                    self._equipo_objetivo_eid = None
                if self._pvp_objetivo_eid == eid_r:
                    self._pvp_objetivo_eid = None
                clave_re = self._jugadores_por_eid.pop(eid_r, None)
                if clave_re is not None:
                    self._jugadores.pop(clave_re, None)
            except Exception:
                pass
            return
        if pid == PID_UPDATE_ATTRIBUTES:
            try:
                eid_u = struct.unpack_from(">q", body, 0)[0]
                n_u = struct.unpack_from(">H", body, 8)[0]
                off_u = 10
                for _i in range(n_u):
                    vmin_u, vmax_u, vval_u = struct.unpack_from(">fff", body, off_u)
                    off_u += 12
                    raw_n, off_u = leer_texto(body, off_u)
                    nombre_u = raw_n.decode("utf-8", "replace")
                    if nombre_u == "generic.health" and (eid_u == 0 or eid_u == self.id_entidad):
                        if vval_u <= 0.0 and not self._muerto and time.monotonic() - self._respawn_confirmado_en < RESPAWN_GRACIA_SALUD:
                            continue
                        self._hp = float(vval_u)
                        self._hp_max = float(vmax_u)
                        if self._hp <= 0.0:
                            self._marcar_muerto()
                        elif self._muerto:
                            self._finalizar_respawn()
            except Exception:
                pass
            return
        if pid == PID_SET_HEALTH:
            try:
                valor_h = float(struct.unpack_from(">i", body, 0)[0])
                if valor_h <= 0.0 and not self._muerto and time.monotonic() - self._respawn_confirmado_en < RESPAWN_GRACIA_SALUD:
                    return
                self._hp = valor_h
                if valor_h <= 0.0:
                    self._marcar_muerto()
                elif self._muerto:
                    self._finalizar_respawn()
            except Exception:
                pass
            return
        if pid == PID_ENTITY_EVENT:
            try:
                eid_ev = struct.unpack_from(">q", body, 0)[0]
                evento_ev = body[8]
                ahora_ev = time.monotonic()
                if eid_ev == 0 or eid_ev == self.id_entidad:
                    if evento_ev == ENTITY_EVENT_DEATH:
                        self._marcar_muerto()
                    elif evento_ev == ENTITY_EVENT_RESPAWN:
                        if self._muerto:
                            self._finalizar_respawn()
                        else:
                            self._hp = max(self._hp, self._hp_max)
                            self._objetivos_muertos.clear()
                            self._auto_equipo_pendiente = True
                    elif evento_ev == ENTITY_EVENT_HURT:
                        self._registrar("Recibí daño (hp %.1f)" % self._hp)
                elif evento_ev == ENTITY_EVENT_DEATH:
                    self._objetivos_muertos[eid_ev] = ahora_ev
            except Exception:
                pass
            return
        if pid == PID_PLAYER_LIST:
            try:
                tipo_pl = body[0]
                cantidad_pl = struct.unpack_from(">i", body, 1)[0]
                off_pl = 5
                if tipo_pl == 0:
                    for _i in range(cantidad_pl):
                        uuid_pl = body[off_pl:off_pl + 16]
                        off_pl += 16
                        eid_pl = struct.unpack_from(">q", body, off_pl)[0]
                        off_pl += 8
                        raw_pl, off_pl = leer_texto(body, off_pl)
                        nombre_pl = raw_pl.decode("utf-8", "replace")
                        _sid_pl, off_pl = leer_texto(body, off_pl)
                        _sdata_pl, off_pl = leer_texto(body, off_pl)
                        if nombre_pl:
                            self._lista_jugadores[nombre_pl.lower()] = nombre_pl
                            self._jugadores_por_uuid[uuid_pl] = (eid_pl, nombre_pl)
                        if nombre_pl.lower() == self.nombre_usuario.lower() and eid_pl and not self.id_entidad:
                            self.id_entidad = eid_pl
                            self._registrar("id real de entidad aprendido: %d" % eid_pl)
                elif tipo_pl == 1:
                    for _i in range(cantidad_pl):
                        uuid_pl = body[off_pl:off_pl + 16]
                        off_pl += 16
                        datos_pl = self._jugadores_por_uuid.pop(uuid_pl, None)
                        if datos_pl is not None:
                            eid_pl, nombre_pl = datos_pl
                            if self._lista_jugadores.get(nombre_pl.lower()) == nombre_pl:
                                self._lista_jugadores.pop(nombre_pl.lower(), None)
                            if self._jugadores_por_eid.get(eid_pl) == nombre_pl.lower():
                                self._jugadores_por_eid.pop(eid_pl, None)
                                self._jugadores.pop(nombre_pl.lower(), None)
            except Exception:
                pass
            return
        if pid == PID_CONTAINER_SET_CONTENT:
            try:
                if body and body[0] not in (0, 121, SPECIAL_ARMOR) and body[0] not in getattr(self, "_inv_ventanas_vistas", set()):
                    if not hasattr(self, "_inv_ventanas_vistas"):
                        self._inv_ventanas_vistas = set()
                    self._inv_ventanas_vistas.add(body[0])
                    self._registrar("Inventario: SET_CONTENT ignorado window=%d slots=%d" % (body[0], struct.unpack_from(">H", body, 1)[0] if len(body) >= 3 else -1))
                if body and body[0] == 0:
                    cantidad_slots = struct.unpack_from(">H", body, 1)[0]
                    off_c = 3
                    slots_c = []
                    for _i in range(cantidad_slots):
                        sid_c, cnt_c, meta_c, off_c = self._leer_slot(body, off_c)
                        slots_c.append([sid_c, cnt_c, meta_c])
                    while len(slots_c) < 36:
                        slots_c.append([0, 0, 0])
                    self._inventario = slots_c[:36]
                    self._auto_equipo_pendiente = True
                    if off_c + 2 <= len(body):
                        n_hotbar = struct.unpack_from(">H", body, off_c)[0]
                        off_c += 2
                        mapeo_hotbar = []
                        for _h in range(n_hotbar):
                            if off_c + 4 > len(body):
                                break
                            mapeo_hotbar.append(struct.unpack_from(">i", body, off_c)[0])
                            off_c += 4
                        self._hotbar_mapeo = mapeo_hotbar
                    troncos_inv = self._contar_item(BLOCK_LOG)
                    if troncos_inv != getattr(self, "_inv_log_prev", -1):
                        self._inv_log_prev = troncos_inv
                        self._registrar("Inventario: troncos=%d" % troncos_inv)
                elif body and body[0] == SPECIAL_ARMOR:
                    cantidad_slots = struct.unpack_from(">H", body, 1)[0]
                    off_c = 3
                    armadura_c = []
                    for _i in range(min(cantidad_slots, 4)):
                        sid_c, cnt_c, meta_c, off_c = self._leer_slot(body, off_c)
                        armadura_c.append([sid_c, cnt_c, meta_c])
                    while len(armadura_c) < 4:
                        armadura_c.append([0, 0, 0])
                    self._armadura = armadura_c
                    self._auto_equipo_pendiente = True
            except Exception:
                pass
            return
        if pid == PID_CONTAINER_SET_SLOT:
            try:
                if body and body[0] not in (0, 121, SPECIAL_ARMOR) and body[0] not in getattr(self, "_inv_ventanas_vistas", set()):
                    if not hasattr(self, "_inv_ventanas_vistas"):
                        self._inv_ventanas_vistas = set()
                    self._inv_ventanas_vistas.add(body[0])
                    self._registrar("Inventario: SET_SLOT ignorado window=%d slot=%d" % (body[0], struct.unpack_from(">H", body, 1)[0] if len(body) >= 3 else -1))
                if body and body[0] == 0:
                    slot_c = struct.unpack_from(">H", body, 1)[0]
                    sid_c, cnt_c, meta_c, _off_c = self._leer_slot(body, 5)
                    while len(self._inventario) < 36:
                        self._inventario.append([0, 0, 0])
                    if 0 <= slot_c < 36:
                        self._inventario[slot_c] = [sid_c, cnt_c, meta_c]
                        self._auto_equipo_pendiente = True
                    troncos_inv = self._contar_item(BLOCK_LOG)
                    if troncos_inv != getattr(self, "_inv_log_prev", -1):
                        self._inv_log_prev = troncos_inv
                        self._registrar("Inventario: troncos=%d" % troncos_inv)
                elif body and body[0] == SPECIAL_ARMOR:
                    slot_c = struct.unpack_from(">H", body, 1)[0]
                    sid_c, cnt_c, meta_c, _off_c = self._leer_slot(body, 5)
                    if 0 <= slot_c < 4:
                        self._armadura[slot_c] = [sid_c, cnt_c, meta_c]
                        self._auto_equipo_pendiente = True
                elif body and body[0] == 121:
                    slot_f = struct.unpack_from(">H", body, 1)[0]
                    sid_f, cnt_f, meta_f, _off_f = self._leer_slot(body, 5)
                    if sid_f > 0:
                        self._inv_flotante[slot_f] = [sid_f, cnt_f, meta_f]
                    else:
                        self._inv_flotante.pop(slot_f, None)
            except Exception:
                pass
            return
        if pid == PID_CRAFTING_DATA:
            try:
                total_e = struct.unpack_from(">i", body, 0)[0]
                off_e = 4
                recetas_e = []
                for _i in range(total_e):
                    tipo_e, len_e = struct.unpack_from(">ii", body, off_e)
                    off_e += 8
                    datos_e = body[off_e:off_e + len_e]
                    off_e += len_e
                    if tipo_e == 0:
                        cnt_e = struct.unpack_from(">i", datos_e, 0)[0]
                        off_d = 4
                        entradas_e = []
                        for _j in range(cnt_e):
                            datos_s = self._leer_slot(datos_e, off_d)
                            entradas_e.append([datos_s[0], datos_s[1], datos_s[2]])
                            off_d = datos_s[3]
                        struct.unpack_from(">i", datos_e, off_d)
                        off_d += 4
                        res_s = self._leer_slot(datos_e, off_d)
                        off_d = res_s[3]
                        recetas_e.append((0, entradas_e, [res_s[0], res_s[1], res_s[2]], datos_e[off_d:off_d + 16]))
                    elif tipo_e == 1:
                        ancho_e, alto_e = struct.unpack_from(">ii", datos_e, 0)
                        off_d = 8
                        entradas_e = []
                        for _j in range(ancho_e * alto_e):
                            datos_s = self._leer_slot(datos_e, off_d)
                            entradas_e.append([datos_s[0], datos_s[1], datos_s[2]])
                            off_d = datos_s[3]
                        struct.unpack_from(">i", datos_e, off_d)
                        off_d += 4
                        res_s = self._leer_slot(datos_e, off_d)
                        off_d = res_s[3]
                        recetas_e.append((1, (ancho_e, alto_e, entradas_e), [res_s[0], res_s[1], res_s[2]], datos_e[off_d:off_d + 16]))
                if recetas_e:
                    self._recetas = recetas_e
                    self._registrar("recetas recibidas: %d" % len(recetas_e))
            except Exception:
                pass
            return
        if pid == PID_CONTAINER_OPEN:
            try:
                self._ventana_crafteo = body[0]
            except Exception:
                pass
            return
        if pid == PID_FULL_CHUNK_DATA:
            self.chunks_vistos += 1
            self._procesar_chunk(body)
            return
        if pid == PID_UPDATE_BLOCK:
            try:
                bx, bz = struct.unpack_from(">ii", body, 0)
                by = body[8]
                bid = body[9]
                bmeta = body[10] & 0x0F
                if bid == BLOCK_LOG:
                    self._troncos[(bx, by, bz)] = bmeta
                else:
                    self._troncos.pop((bx, by, bz), None)
                if bid == BLOCK_STONE:
                    self._piedras.add((bx, by, bz))
                else:
                    self._piedras.discard((bx, by, bz))
                if bid in (8, 9):
                    self._aguas.add((bx, by, bz))
                else:
                    self._aguas.discard((bx, by, bz))
                if bid in (81, 10, 11):
                    self._peligros.add((bx, by, bz))
                else:
                    self._peligros.discard((bx, by, bz))
                if bid == 0:
                    self._recalcular_piso_quitar(bx, by, bz)
                elif bid not in (17, 18, 1, 8, 9):
                    self._otros_solidos.add((bx, by, bz))
                    if bid not in (31, 32, 37, 38, 6, 81, 10, 11):
                        piso_actual_ub = self._pisos.get((bx, bz))
                        if piso_actual_ub is None or by > piso_actual_ub:
                            self._pisos[(bx, bz)] = by
                if self._farm_mesa_pos is not None and (bx, by, bz) == self._farm_mesa_pos:
                    if bid == ITEM_WORKBENCH:
                        self._farm_mesa_ok = True
                    elif self._farm_mesa_ok or bid != 0:
                        self._farm_mesa_pos = None
                        self._farm_mesa_ok = False
                if bid == 18:
                    self._hojas.add((bx, by, bz))
                else:
                    self._hojas.discard((bx, by, bz))
                if bid in (2, 3):
                    self._tierras.add((bx, by, bz))
                else:
                    self._tierras.discard((bx, by, bz))
                if bid != 0 and bid != 18:
                    if by > self._suelos.get((bx, bz), -1):
                        self._suelos[(bx, bz)] = by
                if self.es_farm and self._farm_fase in ("confirmar", "romper") and self._farm_pendiente == (bx, by, bz) and bid == 0:
                    self._registrar("Farm: tronco roto en %s, a recogerlo" % ((bx, by, bz),))
                    self._farm_pendiente = None
                    self._farm_item_eid = None
                    self._farm_item_ok = False
                    self._farm_recogida_paso = 0
                    self._farm_recogida_mejor = None
                    self._farm_recogida_inicio = time.monotonic()
                    self._farm_obstruccion_fallos = 0
                    self._farm_fase = "recoger"
                    self._farm_desde = time.monotonic()
                    self._farm_prog_desde = 0.0
                elif self.es_farm and self._farm_fase == "confirmar" and self._farm_pendiente == (bx, by, bz) and bid == BLOCK_LOG:
                    self._farm_rechazado = True
            except Exception:
                pass
            return
        if pid == PID_CHUNK_RADIUS_UPDATED:
            return

    @staticmethod
    # Script creado por Toki | @Toki-2626 en youtube
    def _sugerir_cambio_auth(sent, clean_text):
        traducir = clean_text.casefold()
        partes = (sent or "").split()
        verbo = partes[0] if partes else ""
        clave = partes[1] if len(partes) > 1 else "toki8883"
        if verbo == "/register":
            if (("already" in traducir and ("regist" in traducir or "/login" in traducir))
                    or "ya está registrado" in traducir or "ya estas registrado" in traducir
                    or "already registered" in traducir or "use /login" in traducir or "usa /login" in traducir):
                return "/login " + clave
        elif verbo == "/login":
            if ("not registered" in traducir or "isn't registered" in traducir or "no registrado" in traducir
                    or "aún no registrado" in traducir or "register first" in traducir
                    or "primero regístrate" in traducir or "need to register" in traducir):
                return "/register " + clave
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _cambiar_auth_si_pide(self, text):
        if not self._auth_enviado or self._auth_cambiado:
            return
        if time.monotonic() > self._auth_hasta:
            return
        clean = re.sub(r"§.", "", text)
        sugg = self._sugerir_cambio_auth(self._auth_enviado, clean)
        if sugg:
            self._auth_cambiado = True
            self._auth_enviado = sugg
            self._autenticado = False
            self._auth_hasta = time.monotonic() + 15.0
            self._auth_cuando = time.monotonic()
            self._enviar_paquete(build_text_chat(self.nombre_usuario, sugg))
            self._registrar(col(traducir("log_auth_switch", cmd=sugg), "1;33"))

    # Script creado por Toki | @Toki-2626 en youtube
    def _extraer_codigo(self, limpio):
        if _capcha is None:
            return None
        return _capcha.extraer_codigo(limpio)

    # Script creado por Toki | @Toki-2626 en youtube
    def _extraer_mate(self, limpio):
        if _capcha is None or not hasattr(_capcha, "extraer_mate"):
            return None
        return _capcha.extraer_mate(limpio)

    # Script creado por Toki | @Toki-2626 en youtube
    def _es_codigo_erroneo(self, limpio):
        if _capcha is not None and hasattr(_capcha, "es_codigo_erroneo"):
            return _capcha.es_codigo_erroneo(limpio)
        return (any(p in limpio for p in (
            "codigo erroneo", "código erróneo", "codigo incorrecto",
            "código incorrecto", "codigo invalido", "código inválido",
            "wrong code", "incorrect code", "invalid code", "wrong captcha"))
            or ("wrong" in limpio and ("code" in limpio or "captcha" in limpio)))

    # Script creado por Toki | @Toki-2626 en youtube
    def _es_respuesta_incorrecta(self, limpio):
        if _capcha is not None and hasattr(_capcha, "es_respuesta_incorrecta"):
            return _capcha.es_respuesta_incorrecta(limpio)
        return "respuesta incorrecta" in limpio

    # Script creado por Toki | @Toki-2626 en youtube
    def _es_limite_intentos(self, limpio):
        if _capcha is not None and hasattr(_capcha, "es_limite_intentos"):
            return _capcha.es_limite_intentos(limpio)
        return "demasiados intentos" in limpio

    # Script creado por Toki | @Toki-2626 en youtube
    def _es_no_disponible(self, limpio):
        if _capcha is not None and hasattr(_capcha, "es_no_disponible"):
            return _capcha.es_no_disponible(limpio)
        return "no hay captcha disponible" in limpio

    # Script creado por Toki | @Toki-2626 en youtube
    def _es_auth_requerida(self, limpio):
        return (("must" in limpio and ("/register" in limpio or "/login" in limpio))
                or ("necesitas" in limpio and ("registr" in limpio or "iniciar sesion" in limpio or "loguear" in limpio)))

    # Script creado por Toki | @Toki-2626 en youtube
    @staticmethod
    def _es_auth_exitosa(limpio):
        if any(p in limpio for p in (
                "ya estas login", "ya estas logueado", "ya estas autenticado",
                "has iniciado sesion", "sesion iniciada")):
            return True
        if ("cuenta" in limpio and ("creada" in limpio or "registrada" in limpio)
                and any(p in limpio for p in ("exito", "correctamente", "correcta"))):
            return True
        if (("regist" in limpio or "login" in limpio or "autentic" in limpio)
                and any(p in limpio for p in ("successful", "correctamente", "correcta",
                                              "exitos", "success", "exito"))):
            return True
        return False

    # Script creado por Toki | @Toki-2626 en youtube
    def _mostrar_chat(self, body):
        try:
            typ = body[0]
            off = 1
            if typ in (TEXT_TYPE_CHAT, 3):
                src, off = leer_texto(body, off)
                msg, off = leer_texto(body, off)
                text = msg.decode("utf-8", "replace")
                remitente = src.decode("utf-8", "replace")
                self._registrar("chat [%s] %s" % (remitente, text))
                if self.es_farm and getattr(self, "_farm_modo", "automatico") == "parcial" and remitente.lower() == (self.farm_usuario or "").lower() and "confirmo" in text.lower():
                    if not getattr(self, "_farm_parcial_confirmado", False):
                        self._farm_parcial_confirmado = True
                        self._registrar("Farm parcial: confirmacion recibida de %s por chat" % remitente)
            elif typ == 2:
                msg, off = leer_texto(body, off)
                text = msg.decode("utf-8", "replace")
                self._registrar("server: " + text)
            else:
                msg, off = leer_texto(body, off)
                text = msg.decode("utf-8", "replace")
                self._registrar("server: " + text)
            limpio = _capcha.limpiar(text) if _capcha is not None else re.sub(r"§.", "", text).lower()
            if _capcha is not None and _capcha.es_verificado(limpio):
                self._captcha_codigo = None
                self._captcha_verificado = True
                if not self._autenticado:
                    self.auth_enviado = False
                    self._auth_reintentos = 0
                if self._me_autentique_pendiente:
                    self._me_autentique_pendiente = False
                    self._enviar_paquete(build_text_chat(self.nombre_usuario, "me autentique"))
            elif self._es_codigo_erroneo(limpio) or self._es_respuesta_incorrecta(limpio):
                self._captcha_codigo = None
                self._captcha_reenviado = True
            elif self._es_limite_intentos(limpio):
                self._captcha_codigo = None
                self._captcha_reenviado = True
                if self._captcha_modo == "mate" and self._captcha_ultimo:
                    self._captcha_codigo = self._captcha_ultimo
                    self._captcha_responder_en = time.monotonic() + 30.0
                    self._captcha_respondido_en = 0.0
            elif self._es_no_disponible(limpio):
                self._captcha_codigo = None
                self._captcha_verificado = True
            else:
                mate_c = self._extraer_mate(limpio)
                if mate_c is not None:
                    if mate_c != self._captcha_ultimo or self._captcha_modo != "mate":
                        self._captcha_modo = "mate"
                        self._captcha_codigo = mate_c
                        self._captcha_ultimo = mate_c
                        self._captcha_verificado = False
                        self._captcha_reenviado = False
                        self._captcha_responder_en = time.monotonic() + 0.8
                else:
                    codigo_c = self._extraer_codigo(limpio)
                    if codigo_c and (codigo_c != self._captcha_ultimo or self._captcha_modo != "codigo"):
                        self._captcha_modo = "codigo"
                        self._captcha_codigo = codigo_c
                        self._captcha_ultimo = codigo_c
                        self._captcha_verificado = False
                        self._captcha_reenviado = False
                        self._captcha_responder_en = time.monotonic() + 0.8
            if (self._captcha_modo == "mate" and self._captcha_ultimo
                    and not self._captcha_verificado and self._es_auth_requerida(limpio)
                    and not self._captcha_codigo):
                self._captcha_codigo = self._captcha_ultimo
                self._captcha_respondido_en = 0.0
                self._captcha_reenviado = False
                self._captcha_responder_en = time.monotonic() + 0.5
            if ("unknown command" in limpio or "commands.generic.notfound" in limpio
                    or "comando desconocido" in limpio or "comando no encontrado" in limpio):
                self._sin_auth_plugin = True
            if self._es_auth_exitosa(limpio):
                if not self._autenticado:
                    self._autenticado = True
                    if (self._captcha_modo != "mate" and self._captcha_ultimo
                            and not self._captcha_codigo):
                        self._captcha_verificado = True
                    if self._captcha_codigo:
                        self._me_autentique_pendiente = True
                        if self._captcha_modo == "mate" and self._captcha_responder_en > time.monotonic() + 0.2:
                            self._captcha_responder_en = time.monotonic() + 0.2
                    else:
                        self._enviar_paquete(build_text_chat(self.nombre_usuario, "me autentique"))
            self._cambiar_auth_si_pide(text)
        except Exception:
            pass

    # Script creado por Toki | @Toki-2626 en youtube
    def _puede_usar_comandos(self):
        if getattr(self, "_sin_auth_plugin", False):
            return True
        if self._autenticado:
            return True
        if self._auth_enviado is None:
            return True
        return time.monotonic() - self._auth_cuando > 20.0

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_auth_y_mensaje(self):
        if self._muerto or self._captcha_bloquea_auth():
            return
        if time.monotonic() < getattr(self, "_auth_espera_hasta", 0.0):
            return
        if self.auth_enviado:
            if not self._autenticado and getattr(self, "_auth_reintentos", 0) < 1 and time.monotonic() - self._auth_cuando > 12.0:
                self._auth_reintentos = getattr(self, "_auth_reintentos", 0) + 1
                self.auth_enviado = False
            else:
                return
        self.auth_enviado = True
        self._autenticado = False
        self._auth_enviado = self.comando_auth
        self._auth_hasta = time.monotonic() + 15.0
        self._auth_cuando = time.monotonic()
        self._enviar_paquete(build_text_chat(self.nombre_usuario, self.comando_auth))
        self._registrar(traducir("log_command_sent", cmd=self.comando_auth))
        if self.al_entrar is not None and not self._entrada_anotada:
            self._entrada_anotada = True
            try:
                self.al_entrar()
            except Exception:
                pass
        if self.mensaje_personalizado and self.veces == 0:
            self._registrar(traducir("log_times_zero"))
        elif self.mensaje_personalizado:
            self._repitiendo = True
            self._restantes = None if self.veces is None else self.veces
            self._siguiente_envio = time.monotonic() + max(self.delay, 1.0)

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_mensaje_una_vez(self):
        self._enviar_paquete(build_text_chat(self.nombre_usuario, self.mensaje_personalizado))
        self._mensajes_enviados += 1
        if self.veces is None:
            self._registrar("Mensaje enviado (%d, indefinido): %r"
                      % (self._mensajes_enviados, self.mensaje_personalizado))
        else:
            self._registrar("Mensaje enviado (%d/%d): %r"
                      % (self._mensajes_enviados, self.veces, self.mensaje_personalizado))

    # Script creado por Toki | @Toki-2626 en youtube
    def _comprobar_repeticiones(self):
        if not self._repitiendo or not self.mensaje_personalizado or self._muerto or self._captcha_bloquea():
            return
        now = time.monotonic()
        if now < self._siguiente_envio:
            return
        self._enviar_mensaje_una_vez()
        self._siguiente_envio = now + max(float(self.delay), INTERVALO_MIN_MENSAJE)
        if self._restantes is not None:
            self._restantes -= 1
            if self._restantes <= 0:
                self._repitiendo = False
                self._registrar(traducir("log_messages_completed", n=self._mensajes_enviados))

    # Script creado por Toki | @Toki-2626 en youtube
    def _reiniciar_sesion(self):
        self.estado = STATE_NEW
        with self._candado_envio:
            self.seq_envio = 0
            self.siguiente_mensaje = 0
            self.siguiente_orden = 0
            self._siguiente_split = 0
            self.reenvios = {}
        self.ultimo_seq = -1
        self.inicio_ventana = -1
        self.fin_ventana = WINDOW_SIZE
        self.ventana_recibida = set()
        self.cola_acks = []
        self.cola_nacks = []
        self.ultimo_fiable = -1
        self.ventana_fiable = {}
        self.paquetes_partidos = {}
        self.buzon_interno = []
        self.login_ok_el = None
        self.inicio_juego_el = None
        self.momento_spawn = None
        self.auth_enviado = False
        self._auth_espera_hasta = 0.0
        self._pago_enviado = False
        self.radio_enviado = False
        self.chunks_vistos = 0
        self._ultimo_ping = time.monotonic()
        self._hp = 20.0
        self._hp_max = 20.0
        self._muerto = False
        self._respawn_intentos = 0
        self._respawn_siguiente = 0.0
        self._respawn_ultimo_envio = 0.0
        self._respawn_desde = 0.0
        self._respawn_pos = None
        self._respawn_confirmado_en = -1e9
        self._pvp_objetivo_eid = None
        self._pvp_objetivo_nombre = ""
        self._pvp_siguiente_ataque = 0.0
        self._pvp_combate_desde = 0.0
        self._pvp_esquiva_hasta = 0.0
        self._pvp_ultimo_objetivo = None
        self._armadura = [[0, 0, 0] for _ in range(4)]
        self._auto_equipo_pendiente = True
        self._auto_equipo_proximo = 0.0
        self._objetivos_muertos = {}
        self._equipo_objetivo_eid = None
        self._equipo_objetivo_desde = 0.0
        self._equipo_ignorados = {}
        self._sprint_activo = False
        self._impulso = None
        self._auth_enviado = None
        self._auth_hasta = 0.0
        self._auth_cuando = 0.0
        self._auth_cambiado = False
        self._autenticado = False
        self._entrada_anotada = False
        self._repitiendo = False
        self._restantes = 0
        self._siguiente_envio = 0.0
        self._mensajes_enviados = 0
        self.id_entidad = None
        self.posicion = None
        self.ancla = None
        self.yaw = 0.0
        self.pitch = 0.0
        self._objetivo = None
        self._limite_objetivo = 0.0
        self._siguiente_movimiento = 0.0
        self._primer_paso = True
        self._saltos = 0
        self._ultimo_paso_en = 0.0
        self._farm_fase = "buscar"
        self._farm_bloque = None
        self._farm_stand = None
        self._farm_recogidos = {}
        self._farm_soltando = []
        self._farm_pendiente = None
        self._farm_prog_pos = None
        self._farm_prog_desde = 0.0
        self._farm_prog_intentos = None
        self._items_suelo = {}
        self._farm_item_eid = None
        self._farm_item_ok = False
        self._farm_recogida_paso = 0
        self._farm_recogida_mejor = None
        self._farm_recogida_inicio = 0.0
        self._farm_recolectados_total = {}
        self._inv_espejo = {}
        self._takes_vistos = {}
        self._inv_flotante = {}
        self._flotante_ultimo_intento = 0.0
        self._entidades = {}
        self._gamemode = 0
        self._ajustes_aventura = (0, 0, 0)
        self._captcha_codigo = None
        self._captcha_modo = "codigo"
        self._captcha_responder_en = 0.0
        self._captcha_ultimo = None
        self._captcha_verificado = False
        self._captcha_respondido_en = 0.0
        self._captcha_reenviado = False
        self._auth_reintentos = 0
        self._me_autentique_pendiente = False
        self._farm_hoja_pos = None
        self._farm_hoja_desde = 0.0
        self._farm_obstruccion_max = 2
        self._farm_modo = "automatico"
        self._farm_parcial_estado = ""
        self._farm_parcial_confirmado = False
        self._farm_parcial_intentos = 0
        self._farm_parcial_desde = 0.0
        self._farm_obstruccion_fallos = 0
        self._farm_obstruccion_inicio = 0.0
        self._farm_obstruccion_pos = None
        self._farm_spawn_cuando = 0.0
        self._farm_mina_col = None
        self._farm_mina_obj = None
        self._farm_mina_desde = 0.0
        self._farm_mina_inicio_y = None
        self._farm_mina_rotos = 0
        self._farm_mina_meta = 10
        self._farm_mina_descartadas = set()
        self._farm_salida_cuando = 0.0
        self._farm_salida_pos = None
        self._tierras = ConjuntoBloques()
        self._pisos = {}
        self._aguas = ConjuntoBloques()
        self._peligros = ConjuntoBloques()
        self._otros_solidos = ConjuntoBloques()
        self._errores_parseo = set()
        self._salto_pedido = False
        self._visitadas = {}
        self._metricas = {"saltos": 0, "vuelos": 0}
        self._vuelos_fallidos = {}
        self._camino_modo = ""
        self._vuelo_en_curso = False
        self._farm_drops_eids = {}
        self._farm_drops_aceptados = 0
        self._farm_drops_total = 0
        self._farm_drops_registrados = False
        self._farm_verificar_desde = 0.0
        self._farm_entrega_intentos = 0
        self._farm_dejar_pos = None
        self._loco_estado = "quieto"
        self._velocidad = 0.0
        self._ruta = []
        self._espera_hasta = 0.0
        self._progreso_pos = None
        self._progreso_desde = 0.0
        self._progreso_intentos = None
        self._intentos_movimiento = 0
        self._desvio = None
        self._loco_corregido = False
        self._goto_anotado = False
        self._farm_intentos = 0
        self._farm_stands = []
        self._farm_rechazado = False
        self._entrega_desde = 0.0
        self._farm_tpa_cuando = 0.0
        self._salto_en = 0.0
        self._camino_sin_ruta_desde = 0.0
        self._camino = []
        self._camino_meta = None
        self._camino_bloqueos = {}
        self._camino_prog_pos = None
        self._camino_prog_desde = 0.0
        self._camino_prog_intentos = None
        self._inventario = []
        self._recetas = []
        self._slot_equipado = -1
        self._hotbar_mapeo = []
        self._farm_etapa = "madera"
        self._farm_drop_id = BLOCK_LOG
        self._farm_madera_entregada = False
        self._farm_crafteo_pendiente = None
        self._farm_crafteo_desde = 0.0
        self._farm_crafteo_intentos = 0
        self._farm_mesa_pos = None
        self._farm_mesa_ok = False
        self._farm_mesa_desde = 0.0
        self._farm_mesa_intentos = 0
        self._farm_pico_slot = -1

    # Script creado por Toki | @Toki-2626 en youtube
    def _piso_en(self, x, z):
        clave = (int(math.floor(x)), int(math.floor(z)))
        piso = self._pisos.get(clave)
        if piso is not None:
            return float(piso + 1)
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _tomar_altura_salto(self):
        if self._saltos <= 0:
            return 0.0, False
        idx = len(ARCO_SALTO) - self._saltos
        if idx < 0 or idx >= len(ARCO_SALTO):
            self._saltos = 0
            return 0.0, True
        self._saltos -= 1
        return ARCO_SALTO[idx], self._saltos == 0

    # Script creado por Toki | @Toki-2626 en youtube
    def _aterrizar_salto(self):
        if self.posicion is None:
            return
        x, y0, z = self.posicion
        piso = self._piso_en(x, z)
        if piso is not None and 0.4 < piso - y0 <= 1.15:
            self.posicion = (x, piso, z)

    # Script creado por Toki | @Toki-2626 en youtube
    def _emitir_paso(self, nx, ny, nz, altura_salto=0.0):
        if self._muerto:
            return
        impulso = getattr(self, "_impulso", None)
        if impulso is not None:
            nx += impulso[0]
            ny += impulso[1]
            nz += impulso[2]
            self._impulso = (impulso[0] * 0.82, max(0.0, impulso[1] - 0.09), impulso[2] * 0.82)
            if abs(self._impulso[0]) < 0.02 and abs(self._impulso[2]) < 0.02 and abs(self._impulso[1]) < 0.03:
                self._impulso = None
        pkt = (bytes((PID_MOVE_PLAYER,)) + belong(self.id_entidad)
               + struct.pack(">fff", nx, ny + ALTURA_OJOS + altura_salto, nz)
               + struct.pack(">fff", self.yaw, self.yaw, self.pitch)
               + bytes((0, 1)))
        self.posicion = (nx, ny, nz)
        self._enviar_paquete(pkt)
        ahora = time.monotonic()
        self._ultimo_paso_en = ahora
        self._siguiente_movimiento = ahora + 0.046

    # Script creado por Toki | @Toki-2626 en youtube
    def _mirar_a(self, tx, tz, ty=None):
        if self.estado != STATE_SPAWNED or self.id_entidad is None or self.posicion is None:
            return True
        if self._velocidad > 0.9:
            return False
        ahora = time.monotonic()
        if ahora < self._siguiente_movimiento:
            return False
        x, y, z = self.posicion
        yaw_obj = math.degrees(math.atan2(-(tx - x), tz - z)) % 360.0
        delta = (yaw_obj - self.yaw + 180.0) % 360.0 - 180.0
        if ty is not None:
            dist_xz_p = math.hypot(tx - x, tz - z)
            pitch_obj = max(-60.0, min(60.0, math.degrees(math.atan2((y + ALTURA_OJOS) - ty, dist_xz_p))))
            delta_p = pitch_obj - self.pitch
            if abs(delta) < 2.5 and abs(delta_p) < 3.0:
                return True
        elif abs(delta) < 2.5:
            return True
        dt = ahora - self._ultimo_paso_en if self._ultimo_paso_en > 0 else 0.05
        dt = max(0.02, min(dt, 0.25))
        max_giro = max(self._giro_maximo, 170.0) * dt
        self.yaw = (self.yaw + max(-max_giro, min(max_giro, delta))) % 360.0
        if ty is not None:
            dist_xz_p = math.hypot(tx - x, tz - z)
            pitch_obj = max(-60.0, min(60.0, math.degrees(math.atan2((y + ALTURA_OJOS) - ty, dist_xz_p))))
            max_giro_p = 140.0 * dt
            self.pitch = max(-70.0, min(70.0, self.pitch + max(-max_giro_p, min(max_giro_p, pitch_obj - self.pitch))))
        altura_salto, fin_salto = self._tomar_altura_salto()
        self._emitir_paso(x, y, z, altura_salto)
        if fin_salto:
            self._aterrizar_salto()
        nuevo = (yaw_obj - self.yaw + 180.0) % 360.0 - 180.0
        return abs(nuevo) < 3.0

    # Script creado por Toki | @Toki-2626 en youtube
    def _detener_loco(self):
        if self.posicion is None or self.id_entidad is None:
            self._velocidad = 0.0
            return True
        if self._velocidad <= 0.04:
            self._velocidad = 0.0
            if getattr(self, "_sprint_activo", False):
                self._sprint_activo = False
                self._enviar_accion_bloque(ACTION_STOP_SPRINT, (int(math.floor(self.posicion[0])), int(math.floor(self.posicion[1])), int(math.floor(self.posicion[2]))))
            return True
        ahora = time.monotonic()
        if ahora < self._siguiente_movimiento:
            return False
        x, y, z = self.posicion
        dt = ahora - self._ultimo_paso_en if self._ultimo_paso_en > 0 else 0.05
        dt_real = max(0.02, min(dt, 0.25))
        dt_paso = min(dt_real, 0.06)
        self._velocidad = max(0.0, self._velocidad - 3.2 * dt_real)
        if getattr(self, "_sprint_activo", False) and self._velocidad < 3.4:
            self._sprint_activo = False
            self._enviar_accion_bloque(ACTION_STOP_SPRINT, (int(math.floor(x)), int(math.floor(y)), int(math.floor(z))))
        step = self._velocidad * dt_paso
        if self._primer_paso:
            step = min(step, 0.2)
            self._primer_paso = False
        altura_salto, fin_salto = self._tomar_altura_salto()
        rad = math.radians(self.yaw)
        nx = x - math.sin(rad) * step
        nz = z + math.cos(rad) * step
        piso = self._piso_en(nx, nz)
        y_obj = piso if piso is not None and abs(piso - y) <= 0.6 else y
        ny = y + max(-0.32, min(0.32, y_obj - y))
        self._emitir_paso(nx, ny, nz, altura_salto)
        if fin_salto:
            self._aterrizar_salto()
        return self._velocidad <= 0.04

    # Script creado por Toki | @Toki-2626 en youtube
    def _mover_a(self, destino, llegada=0.45, parar=True):
        if self.estado != STATE_SPAWNED or self.id_entidad is None:
            return False
        if self._auth_enviado and time.monotonic() < self._auth_cuando + 2.0:
            return False
        if self.posicion is None:
            return False
        ahora = time.monotonic()
        if ahora < self._siguiente_movimiento:
            return False
        x, y, z = self.posicion
        tx, ty, tz = destino
        if self._loco_corregido:
            self._loco_corregido = False
            self._velocidad = min(self._velocidad, 1.1)
            self._progreso_pos = None
            self._progreso_desde = 0.0
            self._progreso_intentos = None
            self._ruta = []
        dx_total = tx - x
        dz_total = tz - z
        dist_total = math.hypot(dx_total, dz_total)
        if self._progreso_pos is None:
            self._progreso_pos = (x, z)
            self._progreso_desde = ahora
            self._progreso_intentos = getattr(self, "_intentos_movimiento", 0)
        elif ahora - self._progreso_desde > 1.6:
            movido = math.hypot(x - self._progreso_pos[0], z - self._progreso_pos[1])
            intentos_p = getattr(self, "_intentos_movimiento", 0) - (self._progreso_intentos or 0)
            self._progreso_pos = (x, z)
            self._progreso_desde = ahora
            self._progreso_intentos = getattr(self, "_intentos_movimiento", 0)
        dx = tx - x
        dz = tz - z
        dist = math.hypot(dx, dz)
        if dist < llegada and ty < y - 0.05:
            piso_v = self._piso_en(x, z)
            ny = max(ty, y - 0.25)
            if piso_v is not None:
                ny = max(ny, piso_v)
            if ny < y - 0.01:
                self._velocidad = min(self._velocidad, 0.4)
                self._emitir_paso(x, ny, z)
                return ny <= ty + 0.05
            if piso_v is not None and y > piso_v + 0.05:
                self._velocidad = min(self._velocidad, 0.4)
                self._emitir_paso(x, piso_v, z)
                return False
            self._velocidad = min(self._velocidad, 0.4)
        if dist < llegada and abs(ty - y) < 0.85:
            if parar:
                self._velocidad = min(self._velocidad, 0.5)
            self._desvio = None
            return True
        if dist < 1e-6:
            return abs(ty - y) < 0.85
        dt = ahora - self._ultimo_paso_en if self._ultimo_paso_en > 0 else 0.05
        dt_real = max(0.02, min(dt, 0.25))
        dt_paso = min(dt_real, 0.06)
        variacion = math.sin(ahora * self._frecuencia_variacion + self._fase_variacion)
        amplitud_variacion = 1.2
        yaw_obj = (math.degrees(math.atan2(-dx, dz)) + variacion * amplitud_variacion) % 360.0
        error_yaw = (yaw_obj - self.yaw + 180.0) % 360.0 - 180.0
        if parar:
            freno = math.sqrt(2.0 * 2.6 * max(dist - llegada, 0.0))
            vel_objetivo = min(self._vel_maxima, freno) if dist < 3.0 else self._vel_maxima
            if dist < 1.0:
                vel_objetivo = min(vel_objetivo, 0.55 + 0.9 * dist)
        else:
            vel_objetivo = self._vel_maxima
            if dist < 1.6:
                vel_objetivo = min(vel_objetivo, max(0.85, dist * 1.7))
        vel_objetivo = max(vel_objetivo, 0.55)
        vel_objetivo *= 1.0 + 0.07 * variacion
        if vel_objetivo >= 4.6 and not getattr(self, "_sprint_activo", False):
            self._sprint_activo = True
            self._enviar_accion_bloque(ACTION_START_SPRINT, (int(math.floor(x)), int(math.floor(y)), int(math.floor(z))))
        elif vel_objetivo < 3.4 and getattr(self, "_sprint_activo", False):
            self._sprint_activo = False
            self._enviar_accion_bloque(ACTION_STOP_SPRINT, (int(math.floor(x)), int(math.floor(y)), int(math.floor(z))))
        if abs(error_yaw) > 35.0:
            factor = max(0.30, 0.45 + 0.55 * math.cos(math.radians(min(abs(error_yaw), 88.0))))
            vel_objetivo = min(vel_objetivo, self._vel_maxima * factor + 0.25)
        if abs(error_yaw) > 70.0 and self._velocidad < 0.8:
            self._loco_estado = "girando"
        elif self._velocidad > 0.4:
            self._loco_estado = "caminando"
        bloqueo_jugador = False
        nombre_bloqueo = None
        for nombre_j, datos_j in getattr(self, "_jugadores", {}).items():
            dx_j = datos_j[1] - x
            dz_j = datos_j[3] - z
            if (self.farm_usuario and nombre_j == self.farm_usuario.lower()) or (ahora - datos_j[4] > 5.0 and math.hypot(dx_j, dz_j) >= 0.85):
                continue
            if math.hypot(dx_j, dz_j) < 0.85 and (dx_j * -math.sin(math.radians(self.yaw)) + dz_j * math.cos(math.radians(self.yaw))) > 0.25:
                bloqueo_jugador = True
                nombre_bloqueo = nombre_j
                break
        if bloqueo_jugador:
            if getattr(self, "_bloqueo_nombre", None) == nombre_bloqueo and ahora - getattr(self, "_bloqueo_desde", 0.0) > 2.0:
                bloqueo_jugador = False
            else:
                if getattr(self, "_bloqueo_nombre", None) != nombre_bloqueo:
                    self._bloqueo_nombre = nombre_bloqueo
                    self._bloqueo_desde = ahora
                vel_objetivo = min(vel_objetivo, 0.9)
        else:
            self._bloqueo_nombre = None
        piso_frente_v = self._piso_en(x - math.sin(math.radians(self.yaw)) * 0.9 + 0.5, z + math.cos(math.radians(self.yaw)) * 0.9 + 0.5)
        if piso_frente_v is not None and piso_frente_v > y + 1.6:
            vel_objetivo = min(vel_objetivo, 1.6)
        if self._velocidad < vel_objetivo:
            self._velocidad = min(vel_objetivo, self._velocidad + self._aceleracion * dt_real)
        else:
            self._velocidad = max(vel_objetivo, self._velocidad - 3.4 * dt_real)
        max_giro = self._giro_maximo * dt_paso
        if self._velocidad > 2.5:
            max_giro *= 0.75
        self.yaw = (self.yaw + max(-max_giro, min(max_giro, error_yaw))) % 360.0
        pitch_obj_m = max(-35.0, min(35.0, math.degrees(math.atan2((y + ALTURA_OJOS) - ty, dist))))
        max_giro_pm = 90.0 * dt_paso
        self.pitch = max(-45.0, min(45.0, self.pitch + max(-max_giro_pm, min(max_giro_pm, pitch_obj_m - self.pitch))))
        if self._saltos == 0 and not self._primer_paso and self._velocidad > 0.8 and ahora - self._salto_en > 0.5 and abs(error_yaw) < 30.0:
            piso_actual_s = self._piso_en(x, z)
            rad_salto = math.radians(self.yaw)
            frente_x = int(math.floor(x - math.sin(rad_salto) * 0.75))
            frente_z = int(math.floor(z + math.cos(rad_salto) * 0.75))
            piso_frente = self._piso_en(frente_x + 0.5, frente_z + 0.5)
            if (piso_actual_s is not None and abs(piso_actual_s - y) <= 0.35
                    and piso_frente is not None and y + 0.4 < piso_frente <= y + 1.05
                    and self._celda_libre(frente_x, frente_z, piso_frente)):
                self._saltos = len(ARCO_SALTO)
                self._salto_en = ahora
                self._salto_pedido = False
                self._metricas["saltos"] += 1
        step = self._velocidad * dt_paso
        fin_salto = False
        if self._primer_paso:
            step = min(step, 0.2)
            self._primer_paso = False
            self._velocidad = min(self._velocidad, 1.2)
        en_salto = self._saltos > 0
        if en_salto:
            altura_salto, fin_salto = self._tomar_altura_salto()
        else:
            altura_salto = 0.0
        rad = math.radians(self.yaw)
        nx = x - math.sin(rad) * step
        nz = z + math.cos(rad) * step
        piso = self._piso_en(nx, nz)
        if piso is not None and piso < y - 0.45:
            # Descenso escalonado: avanzar despacio y bajar Y sin quedarse
            # suspendido sobre terreno mas bajo (el cliente controla la Y).
            self._velocidad = min(self._velocidad, 1.8)
            self._saltos = 0
            step_d = min(step, 0.10)
            nx_d = x - math.sin(rad) * step_d
            nz_d = z + math.cos(rad) * step_d
            ny_d = max(piso, y - 0.32)
            self._emitir_paso(nx_d, ny_d, nz_d, 0.0)
            return False
        if en_salto:
            ny = y
            if piso is not None and (piso > y + 1.05 or (piso > y + 0.4 and altura_salto < max(0.55, (piso - y) * 0.6))):
                nx, nz = x, z
        else:
            if piso is not None and piso >= y - 3.5 and (piso <= y + 3.2 or (self._vuelo_en_curso and piso <= y + 6.5)):
                y_obj = piso
            else:
                y_obj = y
            ny = y + max(-0.20, min(0.32, y_obj - y))
            if piso is not None and piso > y + 0.4:
                nx, nz = x, z
        if bloqueo_jugador:
            nx, nz = x, z
        self._intentos_movimiento = getattr(self, "_intentos_movimiento", 0) + 1
        self._emitir_paso(nx, ny, nz, altura_salto)
        if fin_salto:
            piso_land = self._piso_en(nx, nz)
            if piso_land is not None and 0.4 < piso_land - ny <= 1.15:
                self.posicion = (nx, piso_land, nz)
        return False

    # Script creado por Toki | @Toki-2626 en youtube
    def _planificar_ruta(self, radio):
        origen = self.posicion
        destino = None
        for _i in range(8):
            ang = random.uniform(0, 2 * math.pi)
            if self.modo_movimiento == "near":
                dist = random.uniform(1.8, radio)
            else:
                dist = random.uniform(2.5, radio)
            cand = (self.ancla[0] + math.cos(ang) * dist,
                    self.ancla[1],
                    self.ancla[2] + math.sin(ang) * dist)
            if math.hypot(cand[0] - origen[0], cand[2] - origen[2]) < 1.8:
                continue
            if _i < 5 and (int(math.floor(cand[0])), int(math.floor(cand[2]))) in self._visitadas and time.monotonic() - self._visitadas[(int(math.floor(cand[0])), int(math.floor(cand[2])))] < 60.0:
                continue
            destino = cand
            break
        if destino is None:
            destino = self.ancla
        self._ruta = []
        total = math.hypot(destino[0] - origen[0], destino[2] - origen[2])
        if total > 5.0:
            dirx = (destino[0] - origen[0]) / total
            dirz = (destino[2] - origen[2]) / total
            for fraccion, amplitud in ((0.38, 1.2), (0.72, 1.0)):
                desvio = random.uniform(-amplitud, amplitud)
                px = origen[0] + (destino[0] - origen[0]) * fraccion - dirz * desvio
                pz = origen[2] + (destino[2] - origen[2]) * fraccion + dirx * desvio
                piso = self._piso_en(px, pz)
                py = piso if piso is not None else destino[1]
                self._ruta.append((px, py, pz))
        piso_dest = self._piso_en(destino[0], destino[2])
        y_dest = piso_dest if piso_dest is not None else destino[1]
        self._ruta.append((destino[0], y_dest, destino[2]))
        self._registrar(traducir("move_target_log", x=int(destino[0]), z=int(destino[2])))

    # Script creado por Toki | @Toki-2626 en youtube
    def _captcha_bloquea(self):
        if getattr(self, "_captcha_codigo", None):
            return True
        if getattr(self, "_captcha_ultimo", None) and not getattr(self, "_captcha_verificado", False):
            respondido = getattr(self, "_captcha_respondido_en", 0.0)
            if respondido <= 0.0:
                return True
            return time.monotonic() - respondido < CAPTCHA_ESPERA_VERIFICACION
        return False

    # Script creado por Toki | @Toki-2626 en youtube
    def _captcha_bloquea_auth(self):
        if getattr(self, "_captcha_modo", "codigo") == "mate":
            return False
        return self._captcha_bloquea()

    # Script creado por Toki | @Toki-2626 en youtube
    def _responder_capcha_si_toca(self):
        if self._muerto:
            return
        ahora = time.monotonic()
        if self._captcha_codigo and ahora >= self._captcha_responder_en:
            mate = getattr(self, "_captcha_modo", "codigo") == "mate"
            if mate and not self._puede_usar_comandos():
                return
            codigo = self._captcha_codigo
            self._captcha_codigo = None
            self._captcha_respondido_en = ahora
            self._captcha_reenviado = False
            if mate:
                self._enviar_paquete(build_text_chat(self.nombre_usuario, "/captcha " + codigo))
                self._registrar("Captcha contestado: /captcha %s" % codigo)
            else:
                if not self._autenticado:
                    self.auth_enviado = False
                    self._auth_reintentos = 0
                self._enviar_paquete(build_text_chat(self.nombre_usuario, codigo))
                self._registrar("Captcha contestado: %s" % codigo)
            return
        if (self._captcha_ultimo and self._captcha_respondido_en
                and not self._captcha_verificado and not self._captcha_reenviado
                and (getattr(self, "_captcha_modo", "codigo") == "mate" or not self._autenticado)
                and ahora - self._captcha_respondido_en > 5.0):
            mate = getattr(self, "_captcha_modo", "codigo") == "mate"
            if mate and not self._puede_usar_comandos():
                return
            texto = ("/captcha " + self._captcha_ultimo) if mate else self._captcha_ultimo
            self._captcha_reenviado = True
            self._captcha_respondido_en = ahora
            self._enviar_paquete(build_text_chat(self.nombre_usuario, texto))
            self._registrar("Captcha reenviado: %s" % texto)

    # Script creado por Toki | @Toki-2626 en youtube
    def _es_equipo_util(self, sid_i, meta_i=0):
        if sid_i is None or sid_i <= 0:
            return False
        info = info_armadura(sid_i)
        if info is not None:
            ranura = info[0]
            actual = self._armadura[ranura] if ranura < len(self._armadura) else [0, 0, 0]
            if actual and actual[0]:
                info_act = info_armadura(actual[0])
                if info_act is not None and (info[1], info[2]) <= (info_act[1], info_act[2]):
                    return False
            return True
        arma = mejor_arma(sid_i)
        if arma is not None:
            arma_actual = None
            if 0 <= self._slot_equipado < len(self._inventario):
                sid_eq = self._inventario[self._slot_equipado][0]
                if sid_eq > 0:
                    arma_actual = mejor_arma(sid_eq)
            if arma_actual is not None and arma <= arma_actual:
                return False
            return True
        return False

    # Script creado por Toki | @Toki-2626 en youtube
    def _auto_equipar(self, ahora):
        if self.estado != STATE_SPAWNED or self.id_entidad is None or self.posicion is None or self._muerto:
            return False
        while len(self._inventario) < 36:
            self._inventario.append([0, 0, 0])
        if self._inv_espejo:
            self._mover_flotante_a_principal()
        cambio = False
        for ranura in range(4):
            actual = self._armadura[ranura] if ranura < len(self._armadura) else [0, 0, 0]
            rango_actual = (0, 0)
            if actual and actual[0]:
                info_act = info_armadura(actual[0])
                if info_act is not None:
                    rango_actual = (info_act[1], info_act[2])
            mejor_slot = -1
            mejor_rango = rango_actual
            for i, (sid_i, cnt_i, meta_i) in enumerate(self._inventario[:36]):
                if sid_i <= 0 or cnt_i <= 0:
                    continue
                info = info_armadura(sid_i)
                if info is None or info[0] != ranura:
                    continue
                rango = (info[1], info[2])
                if rango > mejor_rango:
                    mejor_rango = rango
                    mejor_slot = i
            if mejor_slot < 0:
                continue
            sid_n, cnt_n, meta_n = self._inventario[mejor_slot]
            viejo = list(actual)
            hotbar_n = mejor_slot if mejor_slot < 9 else 0
            if cnt_n > 1:
                pkt1 = (bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", mejor_slot, hotbar_n)
                        + self._bytes_slot(sid_n, cnt_n - 1, meta_n))
                self._inventario[mejor_slot] = [sid_n, cnt_n - 1, meta_n]
            else:
                pkt1 = (bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", mejor_slot, hotbar_n)
                        + self._bytes_slot(0, 0, 0))
                self._inventario[mejor_slot] = [0, 0, 0]
            self._enviar_paquete(pkt1)
            pkt2 = (bytes((PID_CONTAINER_SET_SLOT, SPECIAL_ARMOR)) + struct.pack(">HH", ranura, 0)
                    + self._bytes_slot(sid_n, 1, meta_n))
            self._enviar_paquete(pkt2)
            self._armadura[ranura] = [sid_n, 1, meta_n]
            if viejo and viejo[0] > 0:
                destino = mejor_slot if self._inventario[mejor_slot][0] == 0 else -1
                if destino < 0:
                    for j in range(36):
                        if self._inventario[j][0] == 0:
                            destino = j
                            break
                if destino >= 0:
                    pkt3 = (bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", destino, destino if destino < 9 else 0)
                            + self._bytes_slot(viejo[0], viejo[1], viejo[2]))
                    self._enviar_paquete(pkt3)
                    self._inventario[destino] = [viejo[0], viejo[1], viejo[2]]
            cambio = True
        if (not self.es_farm) or self._farm_fase == "buscar":
            arma_actual = None
            if 0 <= self._slot_equipado < len(self._inventario):
                sid_eq = self._inventario[self._slot_equipado][0]
                if sid_eq > 0:
                    arma_actual = mejor_arma(sid_eq)
            mejor_slot_w = -1
            mejor_rango_w = arma_actual if arma_actual is not None else (-1, -1)
            for i, (sid_i, cnt_i, meta_i) in enumerate(self._inventario[:36]):
                if sid_i <= 0 or cnt_i <= 0 or i == self._slot_equipado:
                    continue
                rango_w = mejor_arma(sid_i)
                if rango_w is None:
                    continue
                if tuple(rango_w) > tuple(mejor_rango_w):
                    mejor_rango_w = rango_w
                    mejor_slot_w = i
            if mejor_slot_w >= 0 and self._equipar_slot(mejor_slot_w):
                cambio = True
        return cambio

    # Script creado por Toki | @Toki-2626 en youtube
    def _auto_equipo_tick(self, ahora=None):
        if ahora is None:
            ahora = time.monotonic()
        if self.estado != STATE_SPAWNED or self.id_entidad is None or self.posicion is None or self._muerto:
            return False
        if self._auth_enviado and not self._puede_usar_comandos():
            return False
        if self.momento_spawn is not None and ahora - self.momento_spawn < 3.0:
            return False
        if ahora < self._auto_equipo_proximo:
            return False
        pendiente = bool(self._auto_equipo_pendiente)
        self._auto_equipo_pendiente = False
        cambio = self._auto_equipar(ahora)
        self._auto_equipo_proximo = ahora + (0.3 if (pendiente or cambio) else 0.9)
        return cambio

    # Script creado por Toki | @Toki-2626 en youtube
    def _elegir_drop_equipo(self, ahora):
        if self.posicion is None:
            return None
        x0, y0, z0 = self.posicion
        mejor = None
        mejor_dist = None
        for eid_i, datos in list(self._items_suelo.items()):
            if len(datos) < 6:
                continue
            ix, iy, iz, sid_i, meta_i, cnt_i = datos[:6]
            if cnt_i <= 0:
                continue
            ignorado = self._equipo_ignorados.get(eid_i)
            if ignorado is not None:
                if ahora - ignorado < 15.0:
                    continue
                self._equipo_ignorados.pop(eid_i, None)
            if not self._es_equipo_util(sid_i, meta_i):
                continue
            dist = math.sqrt((ix - x0) ** 2 + (iy - y0) ** 2 + (iz - z0) ** 2)
            if dist > EQUIPO_RADIO_RECOGIDA:
                continue
            if mejor_dist is None or dist < mejor_dist:
                mejor_dist = dist
                mejor = (eid_i, ix, iy, iz, sid_i, meta_i, cnt_i)
        return mejor

    # Script creado por Toki | @Toki-2626 en youtube
    def _recoger_equipo_tick(self, ahora=None):
        if ahora is None:
            ahora = time.monotonic()
        if self.estado != STATE_SPAWNED or self.id_entidad is None or self.posicion is None or self._muerto:
            return False
        if self._auth_enviado and not self._puede_usar_comandos():
            return False
        for clave_i, ts_i in list(self._equipo_ignorados.items()):
            if ahora - ts_i > 60.0:
                self._equipo_ignorados.pop(clave_i, None)
        eid_obj = self._equipo_objetivo_eid
        if eid_obj is not None:
            datos_obj = self._items_suelo.get(eid_obj)
            if datos_obj is None:
                eid_obj = None
                self._equipo_objetivo_eid = None
            elif ahora - self._equipo_objetivo_desde >= 12.0:
                self._equipo_ignorados[eid_obj] = ahora
                self._equipo_objetivo_eid = None
                self._equipo_objetivo_desde = 0.0
                eid_obj = None
            elif not self._es_equipo_util(datos_obj[3], datos_obj[4]):
                self._equipo_objetivo_eid = None
                eid_obj = None
        if eid_obj is None:
            elegido = self._elegir_drop_equipo(ahora)
            if elegido is None:
                return False
            eid_obj = elegido[0]
            self._equipo_objetivo_eid = eid_obj
            self._equipo_objetivo_desde = ahora
        datos = self._items_suelo.get(eid_obj)
        if datos is None:
            self._equipo_objetivo_eid = None
            return False
        tx, ty, tz = datos[0], datos[1], datos[2]
        x, y, z = self.posicion
        dx = tx - x
        dy = ty - y
        dz = tz - z
        dist_h = math.hypot(dx, dz)
        self.yaw, self.pitch = calcular_mirada(x, y, z, tx, ty, tz)
        if dist_h <= 1.6 and abs(dy) <= 2.5:
            if ahora >= self._siguiente_movimiento:
                if dist_h > 0.01:
                    paso = min(0.30, dist_h)
                    nx = x + dx / dist_h * paso
                    nz = z + dz / dist_h * paso
                else:
                    nx, nz = x, z
                self._emitir_paso(nx, y, nz)
            return True
        self._seguir_camino((tx, ty, tz), llegada=0.55)
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _pvp_elegir_objetivo(self, ahora):
        if self.posicion is None:
            return None
        x0, y0, z0 = self.posicion
        excluidos = {self.nombre_usuario.lower()}
        if self._pvp_owner:
            excluidos.add(self._pvp_owner)
        excluidos.update(self._pvp_aliados)
        permitidos = None
        if self._pvp_modo == "lista":
            permitidos = {str(o).lower() for o in self._pvp_objetivos}
        mejor = None
        mejor_dist = None
        for clave, datos in list(self._jugadores.items()):
            if clave in excluidos:
                continue
            if permitidos is not None and clave not in permitidos:
                continue
            if len(datos) < 5:
                continue
            eid_j, jx, jy, jz, visto = datos[:5]
            if ahora - visto > 5.0:
                continue
            muerte_ts = self._objetivos_muertos.get(eid_j)
            if muerte_ts is not None:
                if ahora - muerte_ts < 10.0:
                    continue
                self._objetivos_muertos.pop(eid_j, None)
            dist = math.sqrt((jx - x0) ** 2 + (jy - y0) ** 2 + (jz - z0) ** 2)
            if self._pvp_modo == "aproximadores" and dist > PVP_RADIO_APROXIMADOR:
                continue
            if mejor_dist is None or dist < mejor_dist:
                mejor_dist = dist
                mejor = (clave, eid_j, jx, jy, jz)
        return mejor

    # Script creado por Toki | @Toki-2626 en youtube
    def _pvp_tick(self):
        if self.estado != STATE_SPAWNED or self.id_entidad is None or self.posicion is None or self._muerto:
            return False
        if not self._pvp_activo:
            return False
        ahora = time.monotonic()
        objetivo = self._pvp_elegir_objetivo(ahora)
        if objetivo is None:
            self._pvp_objetivo_eid = None
            self._pvp_objetivo_nombre = ""
            return False
        clave, eid_obj, tx, ty, tz = objetivo
        if self._pvp_objetivo_eid != eid_obj:
            self._pvp_combate_desde = ahora
            self._pvp_esquiva_dir = random.choice((1, -1))
            self._pvp_esquiva_hasta = ahora + random.uniform(1.0, 2.0)
            self._registrar("PvP: objetivo %s eid=%d" % (clave, eid_obj))
        self._pvp_objetivo_eid = eid_obj
        self._pvp_objetivo_nombre = clave
        x, y, z = self.posicion
        yaw_obj, pitch_obj = calcular_mirada(x, y, z, tx, ty, tz)
        self.yaw = yaw_obj
        self.pitch = pitch_obj
        dx = tx - x
        dy = ty - y
        dz = tz - z
        dist = math.sqrt(dx * dx + dy * dy + dz * dz)
        dist_h = math.hypot(dx, dz)
        vida_baja = self._hp <= 6.0 or (self._hp_max > 0 and self._hp <= self._hp_max * 0.30)
        if ahora >= self._siguiente_movimiento:
            if vida_baja:
                if dist_h > 0.01:
                    nx = x - (dx / dist_h) * 0.30
                    nz = z - (dz / dist_h) * 0.30
                else:
                    nx = x - 0.30
                    nz = z
                self._emitir_paso(nx, y, nz)
            elif dist > 3.0 and dist_h > 0.01:
                paso = min(0.38, dist - 2.6)
                nx = x + (dx / dist) * paso
                nz = z + (dz / dist) * paso
                self._emitir_paso(nx, y, nz)
            else:
                if ahora >= self._pvp_esquiva_hasta:
                    self._pvp_esquiva_dir = -self._pvp_esquiva_dir
                    self._pvp_esquiva_hasta = ahora + random.uniform(0.9, 1.8)
                if dist_h > 0.01:
                    ux, uz = dx / dist_h, dz / dist_h
                else:
                    ux, uz = 1.0, 0.0
                sx = -uz * self._pvp_esquiva_dir
                sz = ux * self._pvp_esquiva_dir
                if dist < 1.8:
                    nx = x - ux * 0.25 + sx * 0.12
                    nz = z - uz * 0.25 + sz * 0.12
                else:
                    nx = x + sx * 0.30
                    nz = z + sz * 0.30
                self._emitir_paso(nx, y, nz)
        if dist <= PVP_ALCANCE_ATAQUE and ahora >= self._pvp_siguiente_ataque:
            self._enviar_paquete(bytes((PID_INTERACT, ACTION_INTERACT_ATTACK)) + belong(eid_obj))
            self._enviar_paquete(bytes((PID_ANIMATE, ACTION_ANIMATE_SWING)) + belong(self.id_entidad or 0))
            self._pvp_siguiente_ataque = ahora + random.uniform(PVP_CADENCIA_MIN, PVP_CADENCIA_MAX)
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _money_tick(self):
        if self._muerto or not self.modo_money or self._pago_enviado or not self.comando_pago:
            return False
        if not self._auth_enviado or not self._puede_usar_comandos():
            return False
        self._pago_enviado = True
        self._enviar_paquete(build_text_chat(self.nombre_usuario, self.comando_pago))
        self._registrar(traducir("log_money_sent", cmd=self.comando_pago))
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _mover_bot(self):
        self._respawn_tick()
        if self._muerto:
            return
        self._auto_equipo_tick()
        if (self.estado == STATE_SPAWNED and not self._autenticado
                and not getattr(self, "_sin_auth_plugin", False)
                and not self._captcha_bloquea_auth()):
            if not self.auth_enviado or (
                    time.monotonic() - self._auth_cuando > 12.0
                    and getattr(self, "_auth_reintentos", 0) < 1):
                self._enviar_auth_y_mensaje()
        self._responder_capcha_si_toca()
        if self._inv_espejo and time.monotonic() - self._flotante_ultimo_intento > 3.0:
            self._flotante_ultimo_intento = time.monotonic()
            self._mover_flotante_a_principal()
        if self._captcha_bloquea():
            if self.posicion is not None and self.id_entidad is not None and time.monotonic() >= self._siguiente_movimiento:
                self.yaw = (self.yaw + 3.0) % 360.0
                self._emitir_paso(self.posicion[0], self.posicion[1], self.posicion[2])
            return
        if self.es_farm and self._auth_enviado and not self._puede_usar_comandos() and self.posicion is not None and self.id_entidad is not None and time.monotonic() >= self._siguiente_movimiento:
            self._emitir_paso(self.posicion[0], self.posicion[1], self.posicion[2])
        if self.es_farm:
            self._farm_tick()
            return
        if self.estado != STATE_SPAWNED or self.id_entidad is None:
            return
        if self._auth_enviado and not self._puede_usar_comandos():
            return
        if self.modo_money:
            self._money_tick()
            return
        if self.momento_spawn is not None and time.monotonic() - self.momento_spawn < 3.0:
            return
        if self.posicion is None:
            return
        if self._muerto:
            return
        if self.modo_pvp and self._pvp_activo:
            if self._pvp_tick():
                return
        if self.modo_movimiento != "goto":
            if self._recoger_equipo_tick():
                return
        if self.modo_movimiento == "still" or not self.movimiento_activo or self.modo_movimiento == "paused":
            ahora_i = time.monotonic()
            if self.posicion is not None and self.id_entidad is not None and ahora_i >= self._siguiente_movimiento:
                impulso_i = getattr(self, "_impulso", None)
                piso_i = self._piso_en(self.posicion[0], self.posicion[2])
                if impulso_i is not None:
                    self._emitir_paso(self.posicion[0], self.posicion[1], self.posicion[2])
                elif piso_i is not None and self.posicion[1] > piso_i + 0.08:
                    ny_i = max(piso_i, self.posicion[1] - 0.30)
                    self._emitir_paso(self.posicion[0], ny_i, self.posicion[2])
            self._detener_loco()
            if self.modo_movimiento == "paused":
                self._loco_estado = "esperando"
            return
        ahora = time.monotonic()
        if self.modo_movimiento == "goto":
            destino = None
            if self._destino_jugador:
                jugador = self._jugadores.get(self._destino_jugador.lower())
                if jugador is not None and ahora - jugador[4] <= 10.0:
                    destino = (jugador[1], jugador[2], jugador[3])
                elif self._destino_fijo is not None:
                    destino = self._destino_fijo
            elif self._destino_fijo is not None:
                destino = self._destino_fijo
            if destino is None:
                self._detener_loco()
                return
            ty = destino[1]
            if ty is None:
                piso = self._piso_en(destino[0], destino[2])
                ty = piso if piso is not None else self.posicion[1]
            if self._seguir_camino((destino[0], ty, destino[2]), llegada=0.7):
                self._loco_estado = "quieto"
                self._velocidad = 0.0
            return
        if self.ancla is None:
            return
        radio = 20.0 if self.modo_movimiento == "wander" else 5.0
        if self._loco_estado == "quieto":
            if self._espera_hasta == 0.0:
                self._espera_hasta = ahora + random.uniform(0.2, 0.9)
            elif ahora >= self._espera_hasta:
                self._loco_estado = "preparando"
                self._espera_hasta = ahora + random.uniform(0.15, 0.45)
            return
        if self._loco_estado == "preparando":
            if self._espera_hasta == 0.0 or ahora >= self._espera_hasta:
                self._planificar_ruta(radio)
                self._loco_estado = "caminando"
            return
        if self._loco_estado == "esperando":
            self._detener_loco()
            if self._espera_hasta and ahora >= self._espera_hasta:
                self._loco_estado = "preparando"
                self._espera_hasta = ahora + random.uniform(0.15, 0.45)
            return
        if self._loco_estado == "deteniendose":
            if self._detener_loco():
                if random.random() < 0.4:
                    self._loco_estado = "esperando"
                    self._espera_hasta = ahora + random.uniform(0.6, 2.2)
                else:
                    self._loco_estado = "preparando"
                    self._espera_hasta = ahora + random.uniform(0.2, 0.6)
            return
        if not self._ruta:
            self._planificar_ruta(radio)
        if self._ruta:
            if len(self._ruta) > 1:
                llego = self._seguir_camino(self._ruta[0], llegada=0.8, parar=False)
            else:
                llego = self._seguir_camino(self._ruta[0])
            if llego:
                self._ruta.pop(0)
                if not self._ruta:
                    self._loco_estado = "deteniendose"

    # Script creado por Toki | @Toki-2626 en youtube
    def _registrar_error_parseo(self, pid_e, exc_e):
        if pid_e not in self._errores_parseo:
            self._errores_parseo.add(pid_e)
            self._registrar("error de paquete %02x: %s" % (pid_e, exc_e))

    # Script creado por Toki | @Toki-2626 en youtube
    def _mover_flotante_a_principal(self):
        while len(self._inventario) < 36:
            self._inventario.append([0, 0, 0])
        for (sid, meta), total_e in list(self._inv_espejo.items()):
            restante = total_e
            if restante <= 0:
                self._inv_espejo.pop((sid, meta), None)
                continue
            tope = 1 if sid in HERRAMIENTAS_1 else 64
            movidos = 0
            for hueco in range(36):
                if restante <= 0:
                    break
                s2, c2, m2 = self._inventario[hueco]
                if s2 == sid and m2 == meta and c2 < tope:
                    poner = min(tope - c2, restante)
                    nuevo = c2 + poner
                    pkt = (bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", hueco, hueco if hueco < 9 else 0)
                           + self._bytes_slot(sid, nuevo, meta))
                    self._enviar_paquete(pkt)
                    self._inventario[hueco] = [sid, nuevo, meta]
                    restante -= poner
                    movidos += poner
                    self._registrar("Inventario: movidos %d de item %d del flotante al principal (slot %d)" % (poner, sid, hueco))
            for hueco in range(36):
                if restante <= 0:
                    break
                if self._inventario[hueco][0] != 0:
                    continue
                poner = min(tope, restante)
                pkt = (bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", hueco, hueco if hueco < 9 else 0)
                       + self._bytes_slot(sid, poner, meta))
                self._enviar_paquete(pkt)
                self._inventario[hueco] = [sid, poner, meta]
                restante -= poner
                movidos += poner
                self._registrar("Inventario: movidos %d de item %d del flotante al principal (slot %d)" % (poner, sid, hueco))
            resto_espejo = total_e - movidos
            if resto_espejo <= 0:
                self._inv_espejo.pop((sid, meta), None)
            else:
                self._inv_espejo[(sid, meta)] = resto_espejo

    # Script creado por Toki | @Toki-2626 en youtube
    def _tomar_de_creativo(self, item_id, cantidad, meta=0, destino_slot=None):
        while len(self._inventario) < 36:
            self._inventario.append([0, 0, 0])
        if destino_slot is None:
            destino_slot = self._slot_de_item(item_id, meta)
            if destino_slot < 0:
                for i, (s2, c2, m2) in enumerate(self._inventario):
                    if s2 == 0:
                        destino_slot = i
                        break
        if destino_slot is None or destino_slot < 0 or destino_slot >= 36:
            return False
        pkt = bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", destino_slot, destino_slot if destino_slot < 9 else 0) + self._bytes_slot(item_id, cantidad, meta)
        self._enviar_paquete(pkt)
        self._inventario[destino_slot] = [item_id, cantidad, meta]
        self._registrar("Creativo: tomado item %d x%d en slot %d" % (item_id, cantidad, destino_slot))
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _colocar_bloque(self, bloque_bajo):
        slot_b = self._slot_equipado
        if slot_b is None or slot_b < 0 or slot_b >= len(self._inventario):
            return False
        sid_b, cnt_b, meta_b = self._inventario[slot_b]
        if sid_b <= 0:
            return False
        pkt = (bytes((PID_USE_ITEM,)) + struct.pack(">iii", bloque_bajo[0], bloque_bajo[1], bloque_bajo[2])
               + bytes((1,)) + struct.pack(">fff", 0.5, 1.0, 0.5)
               + struct.pack(">fff", self.posicion[0], self.posicion[1] + ALTURA_OJOS, self.posicion[2])
               + struct.pack(">i", slot_b) + self._bytes_slot(sid_b, cnt_b, meta_b))
        self._enviar_paquete(pkt)
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _contar_item(self, item_id, meta=None):
        total = 0
        for sid_i, cnt_i, meta_i in self._inventario:
            if sid_i == item_id and cnt_i > 0 and (meta is None or meta_i == meta):
                total += cnt_i
        total_espejo = sum(v for (sid_e, meta_e), v in self._inv_espejo.items() if sid_e == item_id and (meta is None or meta_e == meta))
        return max(total, total_espejo)

    # Script creado por Toki | @Toki-2626 en youtube
    def _slot_de_item(self, item_id, meta=None):
        for i, (sid_i, cnt_i, meta_i) in enumerate(self._inventario):
            if sid_i == item_id and cnt_i > 0 and (meta is None or meta_i == meta):
                return i
        return -1

    # Script creado por Toki | @Toki-2626 en youtube
    def _bytes_slot(self, sid_i, cnt_i, meta_i):
        if sid_i <= 0:
            return struct.pack(">h", 0)
        return struct.pack(">hBh", sid_i, max(0, min(255, int(cnt_i))), int(meta_i) & 0xFFFF) + struct.pack("<h", 0)

    # Script creado por Toki | @Toki-2626 en youtube
    def _buscar_receta(self, resultado_id, resultado_meta=None):
        for tipo_r, entradas_r, res_r, uuid_r in self._recetas:
            if res_r[0] == resultado_id and (resultado_meta is None or res_r[2] == resultado_meta):
                return (tipo_r, entradas_r, res_r, uuid_r)
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _equipar_slot(self, slot_i):
        if slot_i < 0 or slot_i >= len(self._inventario):
            return False
        sid_i, cnt_i, meta_i = self._inventario[slot_i]
        pkt = (bytes((PID_MOB_EQUIPMENT,)) + belong(self.id_entidad or 0)
               + self._bytes_slot(sid_i, cnt_i, meta_i)
               + bytes((((slot_i + 9) & 0xFF), (slot_i if slot_i < 9 else 0) & 0xFF)))
        self._enviar_paquete(pkt)
        self._slot_equipado = slot_i
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_crafteo(self, resultado_id, resultado_meta=None):
        receta = self._buscar_receta(resultado_id, resultado_meta)
        if receta is None:
            return False
        tipo_r, entradas_r, res_r, uuid_r = receta
        if len(uuid_r) < 16:
            return False
        disponibles = {}
        metas_por_id = {}
        for sid_i, cnt_i, meta_i in self._inventario:
            if sid_i > 0 and cnt_i > 0:
                clave_i = (sid_i, meta_i)
                disponibles[clave_i] = disponibles.get(clave_i, 0) + cnt_i
                metas_por_id.setdefault(sid_i, []).append(meta_i)
        rejilla = [[0, 0, 0] for _i in range(9)]
        if tipo_r == 1:
            ancho_r, alto_r, seq_r = entradas_r
            for idx_r, ing_r in enumerate(seq_r):
                if ancho_r <= 0:
                    continue
                fila_r = idx_r // ancho_r
                col_r = idx_r % ancho_r
                if 0 <= fila_r < 3 and 0 <= col_r < 3:
                    rejilla[fila_r * 3 + col_r] = list(ing_r)
        else:
            pos_r = 0
            for ing_r in entradas_r:
                if pos_r < 9:
                    rejilla[pos_r] = list(ing_r)
                    pos_r += 1
        for idx_r in range(9):
            ing_r = rejilla[idx_r]
            if ing_r[0] <= 0:
                rejilla[idx_r] = [0, 0, 0]
                continue
            clave_r = (ing_r[0], ing_r[2])
            if ing_r[2] == 0xFFFF:
                elegida = None
                for meta_cand in metas_por_id.get(ing_r[0], []):
                    if disponibles.get((ing_r[0], meta_cand), 0) > 0:
                        elegida = meta_cand
                        break
                if elegida is None:
                    return False
                disponibles[(ing_r[0], elegida)] -= 1
                ing_r[2] = elegida
            else:
                if disponibles.get(clave_r, 0) <= 0:
                    return False
                disponibles[clave_r] -= 1
            ing_r[1] = 1
        pkt = (bytes((PID_CRAFTING_EVENT, 0)) + struct.pack(">i", 0) + uuid_r[:16]
               + struct.pack(">i", 9))
        for ing_r in rejilla:
            pkt += self._bytes_slot(ing_r[0], ing_r[1], ing_r[2])
        pkt += struct.pack(">i", 1) + self._bytes_slot(res_r[0], res_r[1], res_r[2])
        self._enviar_paquete(pkt)
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _procesar_chunk(self, body):
        try:
            cx, cz = struct.unpack_from(">ii", body, 0)
            orden = body[8]
            ln = struct.unpack_from(">i", body, 9)[0]
            data = body[13:13 + ln]
        except Exception:
            return
        if len(data) < 32768:
            return
        x0 = cx << 4
        z0 = cz << 4
        peligros = getattr(self, "_peligros", None)
        if peligros is None:
            peligros = ConjuntoBloques()
            self._peligros = peligros
        conjuntos = (self._piedras, self._hojas, self._aguas, peligros, self._otros_solidos, self._tierras)
        for conj in conjuntos:
            if isinstance(conj, ConjuntoBloques):
                conj.descartar_chunk(cx, cz)
            else:
                for p in [p for p in conj if (p[0] >> 4) == cx and (p[2] >> 4) == cz]:
                    conj.discard(p)
        if self._troncos:
            self._troncos = {p: mt for p, mt in self._troncos.items() if (p[0] >> 4) != cx or (p[2] >> 4) != cz}
        for x in range(x0, x0 + 16):
            for z in range(z0, z0 + 16):
                self._suelos.pop((x, z), None)
                self._pisos.pop((x, z), None)

        T = _TABLA_BLOQUES
        m_piedras = [0] * 256
        m_tierras = [0] * 256
        m_otros = [0] * 256
        m_hojas = [0] * 256
        m_aguas = [0] * 256
        m_peligros = [0] * 256
        suelo_y = [-1] * 256
        piso_y = [-1] * 256
        troncos = self._troncos

        if orden == 1:
            metas = data[32768:49152]
            tiene_metas = len(metas) >= 16384
            for y in range(128):
                base = ((y >> 4) << 12) + ((y & 15) << 8)
                layer = data[base:base + 256]
                bit = 1 << y
                for i in range(256):
                    f = T[layer[i]]
                    if not f:
                        continue
                    if f == 35:
                        suelo_y[i] = y
                        piso_y[i] = y
                        m_piedras[i] |= bit
                    elif f == 7:
                        suelo_y[i] = y
                        piso_y[i] = y
                        m_otros[i] |= bit
                    elif f == 67:
                        suelo_y[i] = y
                        piso_y[i] = y
                        m_tierras[i] |= bit
                    elif f == 256:
                        m_hojas[i] |= bit
                    elif f == 1:
                        suelo_y[i] = y
                    elif f == 9:
                        suelo_y[i] = y
                        m_aguas[i] |= bit
                    elif f == 129:
                        suelo_y[i] = y
                        lx = i & 15
                        lz = i >> 4
                        meta = 0
                        if tiene_metas:
                            nidx = ((y & 15) << 8) + (lz << 4) + lx
                            byte_meta = metas[(y >> 4) * 2048 + (nidx >> 1)]
                            meta = (byte_meta >> 4) if (lx & 1) else (byte_meta & 0x0F)
                        troncos[(x0 + lx, y, z0 + lz)] = meta
                    elif f == 21:
                        suelo_y[i] = y
                        m_otros[i] |= bit
                        m_peligros[i] |= bit
                    else:
                        if f & _CS_SUELO:
                            suelo_y[i] = y
                        if f & _CS_OPACO:
                            piso_y[i] = y
                        if f & _CS_OTRO:
                            m_otros[i] |= bit
                        if f & _CS_PIEDRA:
                            m_piedras[i] |= bit
                        if f & _CS_TIERRA:
                            m_tierras[i] |= bit
                        if f & _CS_HOJA:
                            m_hojas[i] |= bit
                        if f & _CS_AGUA:
                            m_aguas[i] |= bit
                        if f & _CS_PELIGRO:
                            m_peligros[i] |= bit
                        if f & _CS_TRONCO:
                            troncos[(x0 + (i & 15), y, z0 + (i >> 4))] = 0
        else:
            for lx in range(16):
                for lz in range(16):
                    i = (lz << 4) | lx
                    base = ((lz << 4) + lx) << 7
                    col = data[base:base + 128]
                    for y in range(128):
                        f = T[col[y]]
                        if not f:
                            continue
                        bit = 1 << y
                        if f == 35:
                            suelo_y[i] = y
                            piso_y[i] = y
                            m_piedras[i] |= bit
                        elif f == 7:
                            suelo_y[i] = y
                            piso_y[i] = y
                            m_otros[i] |= bit
                        elif f == 67:
                            suelo_y[i] = y
                            piso_y[i] = y
                            m_tierras[i] |= bit
                        elif f == 256:
                            m_hojas[i] |= bit
                        elif f == 1:
                            suelo_y[i] = y
                        elif f == 9:
                            suelo_y[i] = y
                            m_aguas[i] |= bit
                        elif f == 129:
                            suelo_y[i] = y
                            troncos[(x0 + lx, y, z0 + lz)] = 0
                        elif f == 21:
                            suelo_y[i] = y
                            m_otros[i] |= bit
                            m_peligros[i] |= bit
                        else:
                            if f & _CS_SUELO:
                                suelo_y[i] = y
                            if f & _CS_OPACO:
                                piso_y[i] = y
                            if f & _CS_OTRO:
                                m_otros[i] |= bit
                            if f & _CS_PIEDRA:
                                m_piedras[i] |= bit
                            if f & _CS_TIERRA:
                                m_tierras[i] |= bit
                            if f & _CS_HOJA:
                                m_hojas[i] |= bit
                            if f & _CS_AGUA:
                                m_aguas[i] |= bit
                            if f & _CS_PELIGRO:
                                m_peligros[i] |= bit
                            if f & _CS_TRONCO:
                                troncos[(x0 + lx, y, z0 + lz)] = 0

        def volcar(conj, wx, wz, mask):
            if not mask:
                return
            if isinstance(conj, ConjuntoBloques):
                conj.add_columna(wx, wz, mask)
                return
            while mask:
                lsb = mask & -mask
                conj.add((wx, lsb.bit_length() - 1, wz))
                mask ^= lsb

        for i in range(256):
            lx = i & 15
            lz = i >> 4
            wx = x0 + lx
            wz = z0 + lz
            sy = suelo_y[i]
            py = piso_y[i]
            if sy >= 0:
                self._suelos[(wx, wz)] = sy
            if py >= 0:
                self._pisos[(wx, wz)] = py
            volcar(self._tierras, wx, wz, m_tierras[i])
            volcar(self._piedras, wx, wz, m_piedras[i])
            volcar(self._hojas, wx, wz, m_hojas[i])
            volcar(self._aguas, wx, wz, m_aguas[i])
            volcar(self._otros_solidos, wx, wz, m_otros[i])
            volcar(self._peligros, wx, wz, m_peligros[i])

    # Script creado por Toki | @Toki-2626 en youtube
    def _piedras_cercanas(self, radio, px, pz):
        if isinstance(self._piedras, ConjuntoBloques):
            return self._piedras.iter_cercano(px, pz, radio)
        return [p for p in self._piedras if abs(p[0] - px) <= radio and abs(p[2] - pz) <= radio]

    # Script creado por Toki | @Toki-2626 en youtube
    def _mascara_columna(self, conj, bx, bz):
        if isinstance(conj, ConjuntoBloques):
            return conj.mascara(bx, bz)
        m = 0
        for p in conj:
            if p[0] == bx and p[2] == bz and 0 <= p[1] < 128:
                m |= 1 << p[1]
        return m

    # Script creado por Toki | @Toki-2626 en youtube
    def _recalcular_piso_quitar(self, bx, by, bz):
        self._otros_solidos.discard((bx, by, bz))
        era_tierra = (bx, by, bz) in self._tierras
        if era_tierra:
            self._tierras.discard((bx, by, bz))
        peligros = getattr(self, "_peligros", None)
        m_p = self._mascara_columna(self._piedras, bx, bz)
        m_t = self._mascara_columna(self._tierras, bx, bz)
        m_o = self._mascara_columna(self._otros_solidos, bx, bz)
        m_pel = self._mascara_columna(peligros, bx, bz) if peligros is not None else 0
        cand = m_t | m_p | (m_o & ~m_pel)
        piso_t = self._pisos.get((bx, bz))
        if era_tierra:
            if piso_t == by:
                self._pisos[(bx, bz)] = cand.bit_length() - 1 if cand else by - 1
            elif piso_t == by + 1 and not ((m_t | m_p | m_o) >> (by + 1)):
                cand_bajo = cand & ((1 << by) - 1)
                self._pisos[(bx, bz)] = cand_bajo.bit_length() - 1 if cand_bajo else by - 1
        elif piso_t == by:
            self._pisos[(bx, bz)] = cand.bit_length() - 1 if cand else by - 1

    # Script creado por Toki | @Toki-2626 en youtube
    def _enviar_accion_bloque(self, accion, bloque):
        if self._muerto:
            return
        bx, by, bz = bloque
        x, _y, z = self.posicion
        dx = (bx + 0.5) - x
        dz = (bz + 0.5) - z
        if abs(dx) > abs(dz):
            face = 5 if dx > 0 else 4
        else:
            face = 3 if dz > 0 else 2
        pkt = (bytes((PID_PLAYER_ACTION,)) + belong(self.id_entidad or 0)
               + struct.pack(">iiiii", accion, bx, by, bz, face))
        self._enviar_paquete(pkt)

    # Script creado por Toki | @Toki-2626 en youtube
    def _soltar_item(self, item_id, meta, cantidad):
        if self._muerto:
            return
        cantidad = max(1, min(64, int(cantidad)))
        for idx_s, (sid_s, cnt_s, meta_s) in enumerate(self._inventario):
            if sid_s == item_id and meta_s == meta and cnt_s >= cantidad:
                resto_s = cnt_s - cantidad
                pkt_m = bytes((PID_CONTAINER_SET_SLOT, 0)) + struct.pack(">HH", idx_s, idx_s if idx_s < 9 else 0) + (self._bytes_slot(item_id, resto_s, meta) if resto_s > 0 else self._bytes_slot(0, 0, 0))
                self._enviar_paquete(pkt_m)
                self._inventario[idx_s] = [item_id, resto_s, meta] if resto_s > 0 else [0, 0, 0]
                break
        pkt = (bytes((PID_DROP_ITEM, 0))
               + struct.pack(">hBh", item_id, max(1, min(64, int(cantidad))), int(meta) & 0x0F)
               + struct.pack("<h", 0))
        self._enviar_paquete(pkt)
        espejo = self._inv_espejo
        if espejo:
            clave_s = (item_id, int(meta) & 0x0F)
            if clave_s in espejo:
                espejo[clave_s] = max(0, espejo[clave_s] - int(cantidad))

    # Script creado por Toki | @Toki-2626 en youtube
    def _farm_entregar_lo_que_hay(self, ahora):
        self._farm_crafteo_pendiente = None
        self._farm_recogidos = {}
        for sid_i, cnt_i, meta_i in self._inventario:
            if cnt_i > 0 and sid_i in (BLOCK_LOG, ITEM_COBBLE):
                clave_i = (sid_i, meta_i)
                self._farm_recogidos[clave_i] = self._farm_recogidos.get(clave_i, 0) + cnt_i
        self._farm_fase = "entregar"
        self._entrega_desde = ahora
        self._farm_tpa_cuando = 0.0
        self._farm_spawn_cuando = 0.0
        self._registrar("Farm: entrego lo que hay en el inventario")

    # Script creado por Toki | @Toki-2626 en youtube
    def _iniciar_crafteo(self, res_id, res_meta, ahora):
        antes = self._contar_item(res_id, res_meta)
        if self._enviar_crafteo(res_id, res_meta):
            self._farm_crafteo_pendiente = (res_id, res_meta, antes)
            self._farm_crafteo_desde = ahora
            self._registrar("Farm: crafteando item %d (tenia %d)" % (res_id, antes))
            return True
        self._farm_crafteo_intentos += 1
        if self._farm_crafteo_intentos >= 3:
            self._farm_crafteo_intentos = 0
            self._farm_entregar_lo_que_hay(ahora)
        return False

    # Script creado por Toki | @Toki-2626 en youtube
    def _colocar_mesa(self, ahora):
        bx = int(math.floor(self.posicion[0]))
        by = int(math.floor(self.posicion[1]))
        bz = int(math.floor(self.posicion[2]))
        if self._farm_mesa_pos is not None and not self._farm_mesa_ok:
            if ahora - self._farm_mesa_desde > 2.0:
                self._farm_mesa_pos = None
                self._farm_mesa_intentos += 1
                self._registrar("Farm: la mesa no se coloco, probando otro lado")
            else:
                return
        lados = ((1, 0), (0, 1), (-1, 0), (0, -1))
        destino_m = None
        suelo_m = None
        for intento_m in range(4):
            dx_m, dz_m = lados[(self._farm_mesa_intentos + intento_m) % 4]
            cx_m, cz_m = bx + dx_m, bz + dz_m
            piso_bloque_m = self._pisos.get((cx_m, cz_m))
            if piso_bloque_m is None:
                continue
            pies_m = int(piso_bloque_m) + 1
            if abs(pies_m - by) > 1:
                continue
            if not self._celda_libre(cx_m, cz_m, pies_m):
                continue
            destino_m = (cx_m, pies_m, cz_m)
            suelo_m = (cx_m, int(piso_bloque_m), cz_m)
            break
        if destino_m is None:
            if ahora - getattr(self, "_farm_mesa_aviso", 0.0) > 5.0:
                self._farm_mesa_aviso = ahora
                self._registrar("Farm: sin sitio libre junto al bot para colocar la mesa")
            return
        if not self._mirar_a(destino_m[0] + 0.5, destino_m[2] + 0.5):
            return
        slot_m = self._slot_de_item(ITEM_WORKBENCH, 0)
        if slot_m < 0:
            self._farm_fase = "buscar"
            return
        if self._slot_equipado != slot_m:
            self._equipar_slot(slot_m)
            self._farm_mesa_desde = ahora
            return
        if ahora - self._farm_mesa_desde < 0.4:
            return
        sid_i, cnt_i, meta_i = self._inventario[slot_m]
        pkt = (bytes((PID_USE_ITEM,)) + struct.pack(">iii", suelo_m[0], suelo_m[1], suelo_m[2])
               + bytes((1,)) + struct.pack(">fff", 0.5, 1.0, 0.5)
               + struct.pack(">fff", self.posicion[0], self.posicion[1] + ALTURA_OJOS, self.posicion[2])
               + struct.pack(">i", slot_m) + self._bytes_slot(sid_i, cnt_i, meta_i))
        self._enviar_paquete(pkt)
        self._farm_mesa_pos = destino_m
        self._farm_mesa_ok = False
        self._farm_mesa_desde = ahora
        self._registrar("Farm: colocando mesa en %s" % (destino_m,))

    # Script creado por Toki | @Toki-2626 en youtube
    def _activar_mesa_y_craftear(self, res_id, res_meta, ahora):
        mx, my, mz = self._farm_mesa_pos
        dx_m = (mx + 0.5) - self.posicion[0]
        dz_m = (mz + 0.5) - self.posicion[2]
        if abs(dx_m) > abs(dz_m):
            cara_m = 4 if dx_m > 0 else 5
        else:
            cara_m = 2 if dz_m > 0 else 3
        slot_m = self._slot_equipado if self._slot_equipado >= 0 else 0
        if 0 <= slot_m < len(self._inventario):
            sid_i, cnt_i, meta_i = self._inventario[slot_m]
        else:
            sid_i, cnt_i, meta_i = 0, 0, 0
        pkt = (bytes((PID_USE_ITEM,)) + struct.pack(">iii", mx, my, mz)
               + bytes((cara_m,)) + struct.pack(">fff", 0.5, 0.5, 0.5)
               + struct.pack(">fff", self.posicion[0], self.posicion[1] + ALTURA_OJOS, self.posicion[2])
               + struct.pack(">i", slot_m) + self._bytes_slot(sid_i, cnt_i, meta_i))
        self._enviar_paquete(pkt)
        self._iniciar_crafteo(res_id, res_meta, ahora)

    # Script creado por Toki | @Toki-2626 en youtube
    def _farm_crafteo_tick(self, ahora):
        if self._farm_crafteo_pendiente is not None:
            self._detener_loco()
        if not self._recetas:
            if ahora - getattr(self, "_ultimo_log_recetas", 0.0) > 10.0:
                self._ultimo_log_recetas = ahora
                self._registrar("Farm: esperando recetas del servidor")
            return
        if not self._puede_usar_comandos():
            return
        if self._farm_crafteo_pendiente is not None:
            res_id, res_meta, antes = self._farm_crafteo_pendiente
            if ahora - self._farm_crafteo_desde > 1.2:
                if self._contar_item(res_id, res_meta) > antes:
                    espejo_c = getattr(self, "_inv_espejo", None)
                    if espejo_c:
                        if res_id == ITEM_PLANK:
                            clave_c = (BLOCK_LOG, res_meta)
                            if clave_c in espejo_c:
                                espejo_c[clave_c] = max(0, espejo_c[clave_c] - 1)
                        elif res_id == ITEM_STONE_PICKAXE:
                            clave_c = (ITEM_COBBLE, 0)
                            if clave_c in espejo_c:
                                espejo_c[clave_c] = max(0, espejo_c[clave_c] - 3)
                    self._registrar("Farm: crafteado item %d (ahora %d)" % (res_id, self._contar_item(res_id, res_meta)))
                    self._farm_crafteo_pendiente = None
                    self._farm_crafteo_intentos = 0
                elif self._farm_crafteo_intentos >= 2:
                    self._registrar("Farm: crafteo fallido para %d" % res_id)
                    self._farm_entregar_lo_que_hay(ahora)
                else:
                    self._farm_crafteo_intentos += 1
                    self._farm_crafteo_pendiente = None
            return
        if self._farm_fase == "craftear":
            if self._contar_item(ITEM_WOOD_PICKAXE) >= 1:
                self._farm_etapa = "piedra"
                self._farm_drop_id = ITEM_COBBLE
                self._farm_recogidos = {}
                self._farm_fase = "buscar"
                self._registrar("Farm: pico de madera listo, a por la piedra")
                return
            if self._contar_item(ITEM_PLANK) < 12 and self._contar_item(BLOCK_LOG) > 0:
                meta_t = None
                for sid_i, cnt_i, meta_i in self._inventario:
                    if sid_i == BLOCK_LOG and cnt_i > 0:
                        meta_t = meta_i
                        break
                if meta_t is not None:
                    self._iniciar_crafteo(ITEM_PLANK, meta_t, ahora)
                return
            if self._contar_item(ITEM_STICK) < 4 and self._contar_item(ITEM_PLANK) >= 2:
                self._iniciar_crafteo(ITEM_STICK, 0, ahora)
                return
            if self._farm_mesa_pos is not None:
                pass
            elif self._contar_item(ITEM_WORKBENCH) < 1 and self._contar_item(ITEM_PLANK) >= 4:
                self._iniciar_crafteo(ITEM_WORKBENCH, 0, ahora)
                return
            elif self._contar_item(ITEM_WORKBENCH) < 1:
                self._farm_fase = "buscar"
                return
            if self._farm_mesa_pos is None or not self._farm_mesa_ok:
                self._colocar_mesa(ahora)
                return
            mx, my, mz = self._farm_mesa_pos
            piso_m = self._piso_en(mx - 0.5, mz + 0.5)
            stand_m = (mx - 0.5, piso_m if piso_m is not None else self.posicion[1], mz + 0.5)
            if self._seguir_camino(stand_m, llegada=0.6):
                if not self._mirar_a(mx + 0.5, mz + 0.5):
                    return
                self._activar_mesa_y_craftear(ITEM_WOOD_PICKAXE, 0, ahora)
            return
        if self._contar_item(ITEM_STONE_PICKAXE) >= 1:
            self._farm_etapa = "piedra_entrega"
            self._farm_drop_id = ITEM_COBBLE
            self._farm_recogidos = {}
            self._farm_fase = "buscar"
            self._registrar("Farm: pico de piedra listo, a seguir picando")
            return
        if self._contar_item(ITEM_STICK) < 2 and self._contar_item(ITEM_PLANK) >= 2:
            self._iniciar_crafteo(ITEM_STICK, 0, ahora)
            return
        if self._farm_mesa_pos is None or not self._farm_mesa_ok:
            if self._contar_item(ITEM_WORKBENCH) < 1 and self._contar_item(ITEM_PLANK) >= 4:
                self._iniciar_crafteo(ITEM_WORKBENCH, 0, ahora)
                return
            if self._contar_item(ITEM_WORKBENCH) < 1:
                self._farm_etapa = "madera"
                self._farm_drop_id = BLOCK_LOG
                self._farm_fase = "buscar"
                return
            self._colocar_mesa(ahora)
            return
        mx, my, mz = self._farm_mesa_pos
        piso_m = self._piso_en(mx - 0.5, mz + 0.5)
        stand_m = (mx - 0.5, piso_m if piso_m is not None else self.posicion[1], mz + 0.5)
        if self._seguir_camino(stand_m, llegada=0.6):
            if not self._mirar_a(mx + 0.5, mz + 0.5):
                return
            self._activar_mesa_y_craftear(ITEM_STONE_PICKAXE, 0, ahora)

    # Script creado por Toki | @Toki-2626 en youtube
    def _celda_libre(self, cx, cz, y_pies):
        pies_i = int(y_pies)
        peligros_c = getattr(self, "_peligros", set())
        if (cx, pies_i - 1, cz) in peligros_c:
            return False
        for pos_c in ((cx, pies_i, cz), (cx, pies_i + 1, cz)):
            if pos_c in self._troncos or pos_c in self._hojas or pos_c in self._piedras or pos_c in self._aguas or pos_c in peligros_c or pos_c in self._otros_solidos or pos_c in getattr(self, "_tierras", set()) or (self._farm_mesa_pos is not None and pos_c == self._farm_mesa_pos):
                return False
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def _planificar_camino(self, destino, permitir_vuelo=False, expansion=14):
        if self.posicion is None:
            return (None, "normal")
        inicio = (int(math.floor(self.posicion[0])), int(math.floor(self.posicion[2])))
        meta = (int(math.floor(destino[0])), int(math.floor(destino[2])))
        if inicio == meta:
            return ([], "normal")
        piso_inicio = self._piso_en(inicio[0] + 0.5, inicio[1] + 0.5)
        if piso_inicio is None:
            piso_inicio = float(int(math.floor(self.posicion[1])))
        ahora_p = time.monotonic()
        for clave_p in [c for c, t in self._camino_bloqueos.items() if t <= ahora_p]:
            del self._camino_bloqueos[clave_p]
        min_x = min(inicio[0], meta[0]) - expansion
        max_x = max(inicio[0], meta[0]) + expansion
        min_z = min(inicio[1], meta[1]) - expansion
        max_z = max(inicio[1], meta[1]) + expansion
        pisos_loc = self._pisos
        piso_cache = {}
        def piso_celda(celda):
            if celda == meta:
                return float(destino[1])
            if celda in piso_cache:
                return piso_cache[celda]
            p_val = pisos_loc.get(celda)
            res_p = float(p_val + 1) if p_val is not None else None
            piso_cache[celda] = res_p
            return res_p
        troncos_loc = self._troncos
        hojas_loc = self._hojas
        piedras_loc = self._piedras
        aguas_loc = self._aguas
        otros_loc = self._otros_solidos
        tierras_loc = getattr(self, "_tierras", set())
        peligros_loc = getattr(self, "_peligros", set())
        mesa_loc = self._farm_mesa_pos
        libre_cache = {}
        def libre_celda(cx_l, cz_l, y_l):
            clave_l = (cx_l, cz_l, int(y_l))
            res_l = libre_cache.get(clave_l)
            if res_l is not None:
                return res_l
            pies_i = int(y_l)
            if (cx_l, pies_i - 1, cz_l) in peligros_loc:
                libre_cache[clave_l] = False
                return False
            for pos_c in ((cx_l, pies_i, cz_l), (cx_l, pies_i + 1, cz_l)):
                if (pos_c in troncos_loc or pos_c in hojas_loc or pos_c in piedras_loc or pos_c in aguas_loc
                        or pos_c in peligros_loc or pos_c in otros_loc or pos_c in tierras_loc
                        or (mesa_loc is not None and pos_c == mesa_loc)):
                    libre_cache[clave_l] = False
                    return False
            libre_cache[clave_l] = True
            return True
        def heuristica(celda):
            dx_h = abs(celda[0] - meta[0])
            dz_h = abs(celda[1] - meta[1])
            return max(dx_h, dz_h) + 0.41 * min(dx_h, dz_h)
        abierto = [(heuristica(inicio), 0.0, inicio)]
        coste = {inicio: 0.0}
        previo = {inicio: None}
        visitados = 0
        meta_alcanzada = None
        while abierto and visitados < 12000:
            _f, g_actual, actual = heapq.heappop(abierto)
            if g_actual > coste.get(actual, 1e18):
                continue
            if actual == meta:
                meta_alcanzada = actual
                break
            visitados += 1
            piso_actual = piso_inicio if actual == inicio else piso_celda(actual)
            if piso_actual is None:
                continue
            for dx_p, dz_p in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                vecino = (actual[0] + dx_p, actual[1] + dz_p)
                if vecino[0] < min_x or vecino[0] > max_x or vecino[1] < min_z or vecino[1] > max_z:
                    continue
                if vecino in self._camino_bloqueos:
                    continue
                if dx_p != 0 and dz_p != 0:
                    lado1 = (actual[0] + dx_p, actual[1])
                    lado2 = (actual[0], actual[1] + dz_p)
                    piso_l1 = piso_celda(lado1)
                    piso_l2 = piso_celda(lado2)
                    if piso_l1 is None or piso_l2 is None:
                        continue
                    if not libre_celda(lado1[0], lado1[1], piso_l1) or not libre_celda(lado2[0], lado2[1], piso_l2):
                        continue
                piso_vecino = piso_celda(vecino)
                if piso_vecino is None:
                    continue
                if not libre_celda(vecino[0], vecino[1], piso_vecino):
                    vy = int(piso_vecino)
                    if vecino != meta or (vecino[0], vy, vecino[1]) in troncos_loc or (vecino[0], vy, vecino[1]) in hojas_loc or (vecino[0], vy, vecino[1]) in piedras_loc or (vecino[0], vy, vecino[1]) in aguas_loc or (vecino[0], vy, vecino[1]) in otros_loc or (vecino[0], vy, vecino[1]) in tierras_loc or (vecino[0], vy + 1, vecino[1]) in tierras_loc or (vecino[0], vy + 1, vecino[1]) in otros_loc or (vecino[0], vy + 1, vecino[1]) in piedras_loc or (vecino[0], vy + 1, vecino[1]) in troncos_loc:
                        continue
                dy_p = piso_vecino - piso_actual
                if dy_p < -3.0 or (dy_p > 1.0 and not permitir_vuelo) or (permitir_vuelo and dy_p > 6.0):
                    continue
                if permitir_vuelo and dy_p > 3.0:
                    ay2 = int(piso_actual) + 2
                    vy2 = int(piso_vecino) + 2
                    if (actual[0], ay2, actual[1]) in troncos_loc or (actual[0], ay2, actual[1]) in hojas_loc or (actual[0], ay2, actual[1]) in piedras_loc:
                        continue
                    if (vecino[0], vy2, vecino[1]) in troncos_loc or (vecino[0], vy2, vecino[1]) in hojas_loc or (vecino[0], vy2, vecino[1]) in piedras_loc or (vecino[0], vy2, vecino[1]) in aguas_loc:
                        continue
                paso_c = math.hypot(dx_p, dz_p) + max(0.0, dy_p) * 1.5 + (2.0 if dy_p < -1.0 else 0.0) + max(0.0, dy_p - 1.0) * 6.0 + (25.0 if dy_p > 3.0 else 0.0)
                for bx_e, bz_e in ((vecino[0] + 1, vecino[1]), (vecino[0] - 1, vecino[1]), (vecino[0], vecino[1] + 1), (vecino[0], vecino[1] - 1)):
                    piso_e = piso_celda((bx_e, bz_e))
                    if piso_e is None:
                        paso_c += 1.5
                    elif piso_e < piso_vecino - 3.0:
                        paso_c += 4.0
                    elif (bx_e, int(piso_e), bz_e) in aguas_loc:
                        paso_c += 3.0
                coste_nuevo = g_actual + paso_c
                if coste_nuevo < coste.get(vecino, 1e18):
                    coste[vecino] = coste_nuevo
                    previo[vecino] = actual
                    heapq.heappush(abierto, (coste_nuevo + heuristica(vecino), coste_nuevo, vecino))
        if meta_alcanzada is None:
            return (None, "vuelo" if permitir_vuelo else "normal")
        celdas = []
        actual = meta
        while actual is not None:
            celdas.append(actual)
            actual = previo.get(actual)
        celdas.reverse()
        puntos = []
        anterior_dir = None
        for idx_p, celda_p in enumerate(celdas[1:], 1):
            padre_p = celdas[idx_p - 1]
            dir_p = (celda_p[0] - padre_p[0], celda_p[1] - padre_p[1])
            piso_p = piso_celda(celda_p)
            if dir_p != anterior_dir and anterior_dir is not None:
                puntos.append((padre_p[0] + 0.5, float(piso_celda(padre_p)), padre_p[1] + 0.5))
            anterior_dir = dir_p
            if idx_p == len(celdas) - 1:
                puntos.append((float(destino[0]), float(destino[1]), float(destino[2])))
        return (puntos, "vuelo" if permitir_vuelo else "normal")

    # Script creado por Toki | @Toki-2626 en youtube
    def _seguir_camino(self, destino, llegada=0.55, parar=True):
        if self.posicion is None:
            return False
        ahora_c = time.monotonic()
        celda_meta = (int(math.floor(destino[0])), int(math.floor(destino[2])))

    # Script creado por Toki | @Toki-2626 en youtube
        def intentar_plan():
            ruta_p, modo_p = self._planificar_camino(destino)
            if ruta_p is None:
                ruta_p, modo_p = self._planificar_camino(destino, expansion=30)
            if ruta_p is None:
                fallo_vuelo = self._vuelos_fallidos.get(celda_meta, 0.0)
                if ahora_c - fallo_vuelo > 60.0:
                    ruta_p, modo_p = self._planificar_camino(destino, permitir_vuelo=True)
            return ruta_p, modo_p

        if self._camino_meta is None or abs(celda_meta[0] - self._camino_meta[0]) + abs(celda_meta[1] - self._camino_meta[1]) > 3 or not self._camino:
            if not self._camino and self._camino_meta == celda_meta and ahora_c < getattr(self, "_camino_reintento_en", 0.0):
                pass
            else:
                self._camino, self._camino_modo = intentar_plan()
                self._camino_reintento_en = ahora_c + 1.0
            if self._camino:
                self._camino_sin_ruta_desde = 0.0
            self._camino_meta = celda_meta
            self._camino_prog_pos = self.posicion
            self._camino_prog_desde = ahora_c
            self._camino_prog_intentos = getattr(self, "_intentos_movimiento", 0)
        if self._camino is None:
            if self._camino_sin_ruta_desde == 0.0:
                self._camino_sin_ruta_desde = ahora_c
            if ahora_c - self._camino_sin_ruta_desde < 6.0:
                self._detener_loco()
                return False
            if ahora_c - self._camino_sin_ruta_desde > 14.0:
                self._registrar("sin camino a destino; abandonando objetivo")
                self._metricas["abandonos"] = self._metricas.get("abandonos", 0) + 1
                self._camino_sin_ruta_desde = 0.0
                self._camino_meta = None
                self._camino_modo = ""
                self._detener_loco()
                return False
            self._detener_loco()
            return False
        if self._camino_prog_pos is None:
            self._camino_prog_pos = self.posicion
            self._camino_prog_desde = ahora_c
            self._camino_prog_intentos = getattr(self, "_intentos_movimiento", 0)
        elif ahora_c - self._camino_prog_desde > 1.8:
            movido_c = math.hypot(self.posicion[0] - self._camino_prog_pos[0], self.posicion[2] - self._camino_prog_pos[2])
            intentos_c = getattr(self, "_intentos_movimiento", 0) - (getattr(self, "_camino_prog_intentos", None) or 0)
            self._camino_prog_pos = self.posicion
            self._camino_prog_desde = ahora_c
            self._camino_prog_intentos = getattr(self, "_intentos_movimiento", 0)
            if movido_c < 0.45 and self._camino and intentos_c >= 6:
                if self._camino_modo == "vuelo":
                    self._vuelos_fallidos[celda_meta] = ahora_c
                siguiente_c = self._camino[0]
                celda_bloqueada = (int(math.floor(siguiente_c[0])), int(math.floor(siguiente_c[2])))
                if celda_bloqueada != celda_meta:
                    self._camino_bloqueos[celda_bloqueada] = ahora_c + 20.0
                self._camino, self._camino_modo = intentar_plan()
                self._camino_reintento_en = ahora_c + 1.0
                if self._camino is None:
                    if self._camino_sin_ruta_desde == 0.0:
                        self._camino_sin_ruta_desde = ahora_c
                    self._detener_loco()
                    return False
        while self._camino and math.hypot(self.posicion[0] - self._camino[0][0], self.posicion[2] - self._camino[0][2]) < 0.6:
            self._visitadas[(int(math.floor(self._camino[0][0])), int(math.floor(self._camino[0][2])))] = ahora_c
            self._camino.pop(0)
        if len(self._visitadas) > 300:
            self._visitadas = {c: t for c, t in self._visitadas.items() if ahora_c - t < 120.0}
        if not self._camino:
            llego_c = self._mover_a(destino, llegada=llegada, parar=parar)
            if llego_c:
                self._camino_meta = None
                self._camino_sin_ruta_desde = 0.0
                self._camino_modo = ""
                self._vuelo_en_curso = False
            return llego_c
        if self._camino_modo == "vuelo":
            piso_actual_c = self._piso_en(self.posicion[0], self.posicion[2])
            if piso_actual_c is not None and self._camino[0][1] > piso_actual_c + 1.0 and not self._vuelo_en_curso:
                self._metricas["vuelos"] += 1
                self._vuelo_en_curso = True
            elif piso_actual_c is not None and self._camino[0][1] <= piso_actual_c + 1.0:
                self._vuelo_en_curso = False
        ultimo_c = len(self._camino) == 1
        llego_c = self._mover_a(self._camino[0], llegada=0.6, parar=parar and ultimo_c)
        if llego_c:
            self._visitadas[(int(math.floor(self._camino[0][0])), int(math.floor(self._camino[0][2])))] = ahora_c
            self._camino.pop(0)
            if not self._camino:
                llego_c = self._mover_a(destino, llegada=llegada, parar=parar)
                if llego_c:
                    self._camino_meta = None
                    self._camino_sin_ruta_desde = 0.0
                    self._camino_modo = ""
                    self._vuelo_en_curso = False
                return llego_c
        return False

# Script creado por Toki | @Toki-2626 en youtube
    def _hoja_bloqueante(self):
        if self.posicion is None:
            return None
        destino_h = None
        columna_objetivo = None
        if self._farm_fase == "recoger" and self._farm_item_eid is not None and self._farm_item_eid in self._items_suelo:
            datos_h = self._items_suelo[self._farm_item_eid]
            destino_h = (datos_h[0], datos_h[2])
            columna_objetivo = (int(math.floor(datos_h[0])), int(math.floor(datos_h[2])))
        elif self._farm_fase == "recoger" and self._farm_bloque is not None:
            destino_h = (self._farm_bloque[0] + 0.5, self._farm_bloque[2] + 0.5)
            columna_objetivo = (self._farm_bloque[0], self._farm_bloque[2])
        if destino_h is not None:
            dx_h = destino_h[0] - self.posicion[0]
            dz_h = destino_h[1] - self.posicion[2]
            dist_h = math.hypot(dx_h, dz_h)
            if dist_h > 0.1:
                dx_h = dx_h / dist_h
                dz_h = dz_h / dist_h
            else:
                rad_h = math.radians(self.yaw)
                dx_h = -math.sin(rad_h)
                dz_h = math.cos(rad_h)
        else:
            rad_h = math.radians(self.yaw)
            dx_h = -math.sin(rad_h)
            dz_h = math.cos(rad_h)
        tierras_h = getattr(self, "_tierras", set())

        def buscar(dx_b, dz_b):
            for paso_h in (1.3, 2.3, 3.3):
                cx_h = int(math.floor(self.posicion[0] + dx_b * paso_h))
                cz_h = int(math.floor(self.posicion[2] + dz_b * paso_h))
                cy_h = int(math.floor(self.posicion[1]))
                piso_col_h = self._piso_en(cx_h + 0.5, cz_h + 0.5)
                if self._farm_fase in ("recoger", "ir") and piso_col_h is not None and piso_col_h > self.posicion[1] + 1.0:
                    pos_cima = (cx_h, int(piso_col_h) - 1, cz_h)
                    if pos_cima in tierras_h or pos_cima in self._otros_solidos or pos_cima in self._piedras or (pos_cima in self._troncos and pos_cima != self._farm_bloque):
                        return pos_cima
                for pos_h in ((cx_h, cy_h + 1, cz_h), (cx_h, cy_h, cz_h)):
                    if (pos_h in tierras_h or pos_h in self._otros_solidos or pos_h in self._piedras or (pos_h in self._troncos and pos_h != self._farm_bloque)) and self._farm_fase in ("recoger", "ir") and ((cx_h, cz_h) == columna_objetivo or piso_col_h is None or piso_col_h > self.posicion[1] + 0.4):
                        return pos_h
                    if pos_h in self._hojas:
                        return pos_h
            return None

        hallado = buscar(dx_h, dz_h)
        if hallado is not None:
            return hallado
        if self._farm_fase in ("recoger", "ir"):
            direcciones = [(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)]
            direcciones.sort(key=lambda d: self._piso_en(self.posicion[0] + d[0], self.posicion[2] + d[1]) or -999.0, reverse=True)
            for dx_d, dz_d in direcciones:
                hallado = buscar(dx_d, dz_d)
                if hallado is not None:
                    return hallado
        return None

# Script creado por Toki | @Toki-2626 en youtube
    def _farm_tick(self):
        if self._muerto or self.estado != STATE_SPAWNED or self.id_entidad is None:
            return
        if self._auth_enviado and not self._puede_usar_comandos():
            return
        if self.momento_spawn is not None and time.monotonic() - self.momento_spawn < 3.0:
            return
        if self.posicion is None:
            return
        ahora = time.monotonic()
        self._responder_capcha_si_toca()
        if ahora - getattr(self, "_ultima_telemetria_en", 0.0) >= 5.0:
            self._ultima_telemetria_en = ahora
            self._escribir_telemetria()
        if self._captcha_bloquea():
            return
        if ahora - self._ultimo_paso_en > 0.12:
            if self._velocidad > 0.9:
                self._detener_loco()
            else:
                if getattr(self, "_sprint_activo", False):
                    self._sprint_activo = False
                    self._enviar_accion_bloque(ACTION_STOP_SPRINT, (int(math.floor(self.posicion[0])), int(math.floor(self.posicion[1])), int(math.floor(self.posicion[2]))))
                self._emitir_paso(self.posicion[0], self.posicion[1], self.posicion[2])
        total = sum(self._farm_recogidos.values())
        if self._farm_fase in ("ir", "recoger", "entregar", "esperar"):
            if self._farm_prog_desde == 0.0 or self._farm_prog_pos is None or getattr(self, "_farm_prog_intentos", None) is None:
                self._farm_prog_desde = ahora
                self._farm_prog_pos = self.posicion
                self._farm_prog_intentos = getattr(self, "_intentos_movimiento", 0)
            elif ahora - self._farm_prog_desde > 3.0:
                intentos_f = getattr(self, "_intentos_movimiento", 0) - (self._farm_prog_intentos or 0)
                sin_ruta_desde_f = getattr(self, "_camino_sin_ruta_desde", 0.0)
                rescate_hueco_f = (self.momento_spawn is not None and ahora - self.momento_spawn > 10.0
                                  and sin_ruta_desde_f > 0.0 and ahora - sin_ruta_desde_f > 6.0)
                if math.hypot(self.posicion[0] - self._farm_prog_pos[0], self.posicion[2] - self._farm_prog_pos[2]) < 1.0 and (intentos_f >= 6 or rescate_hueco_f):
                    hoja_atascada = self._hoja_bloqueante()
                    if hoja_atascada is not None and self._farm_hoja_pos is None and getattr(self, "_farm_obstruccion_fallos", 0) < getattr(self, "_farm_obstruccion_max", 2):
                        self._farm_hoja_pos = hoja_atascada
                        self._farm_hoja_desde = ahora
                        if hoja_atascada in getattr(self, "_tierras", set()):
                            self._registrar("Farm: rompiendo tierra que estorba en %s" % (hoja_atascada,))
                        elif hoja_atascada in self._piedras:
                            self._registrar("Farm: rompiendo piedra que estorba en %s" % (hoja_atascada,))
                        elif hoja_atascada in self._troncos:
                            self._registrar("Farm: rompiendo madera que estorba en %s" % (hoja_atascada,))
                        elif hoja_atascada in self._hojas:
                            self._registrar("Farm: rompiendo hojas que estorban en %s" % (hoja_atascada,))
                        else:
                            self._registrar("Farm: rompiendo bloque que estorba en %s" % (hoja_atascada,))
                    elif self._farm_hoja_pos is None and getattr(self, "_farm_obstruccion_fallos", 0) < getattr(self, "_farm_obstruccion_max", 2):
                        rad_p = math.radians(self.yaw)
                        celda_p = (int(math.floor(self.posicion[0] - math.sin(rad_p))), int(math.floor(self.posicion[1])), int(math.floor(self.posicion[2] + math.cos(rad_p))))
                        conocida_p = (celda_p in self._tierras or celda_p in self._hojas or celda_p in self._piedras
                                      or celda_p in self._otros_solidos or celda_p in self._troncos)
                        if conocida_p and celda_p not in self._aguas and celda_p != self._farm_bloque:
                            self._farm_hoja_pos = celda_p
                            self._farm_hoja_desde = ahora
                            self._farm_hoja_fabricada = False
                            self._registrar("Farm: rompiendo pared del hueco en %s" % (celda_p,))
                    elif self._farm_fase == "ir" and self._farm_stands:
                        self._farm_stand = self._farm_stands.pop(0)
                        self._farm_desde = ahora
                        self._registrar("Farm: atascado, cambiando de lado del tronco")
                self._farm_prog_pos = self.posicion
                self._farm_prog_desde = ahora
                self._farm_prog_intentos = getattr(self, "_intentos_movimiento", 0)
        if self._farm_hoja_pos is not None:
            hoja_p = self._farm_hoja_pos
            if hoja_p not in self._hojas and hoja_p not in getattr(self, "_tierras", set()) and hoja_p not in self._otros_solidos and hoja_p not in self._piedras and hoja_p not in self._troncos:
                era_fabricada_h = getattr(self, "_farm_hoja_fabricada", False)
                self._farm_hoja_pos = None
                self._farm_hoja_fabricada = False
                self._farm_obstruccion_inicio = 0.0
                self._farm_obstruccion_pos = None
                if era_fabricada_h:
                    self._farm_obstruccion_fallos = getattr(self, "_farm_obstruccion_fallos", 0) + 1
                else:
                    self._farm_obstruccion_fallos = 0
                if self._farm_mina_col is not None:
                    self._farm_mina_desde = ahora
                if self._farm_fase in ("recoger", "ir", "buscar"):
                    self._farm_desde = ahora
                    self._farm_prog_desde = 0.0
                return
            if getattr(self, "_farm_obstruccion_pos", None) != hoja_p:
                self._farm_obstruccion_pos = hoja_p
                self._farm_obstruccion_inicio = ahora
            if self._farm_obstruccion_inicio and ahora - self._farm_obstruccion_inicio > 4.0:
                if getattr(self, "_farm_hoja_fabricada", False):
                    self._tierras.discard(hoja_p)
                    self._farm_hoja_fabricada = False
                self._registrar("Farm: bloque que estorba no roto en %s; sigo" % (hoja_p,))
                self._farm_hoja_pos = None
                self._farm_obstruccion_inicio = 0.0
                self._farm_obstruccion_pos = None
                self._farm_obstruccion_fallos = getattr(self, "_farm_obstruccion_fallos", 0) + 1
                return
            if hoja_p in self._piedras:
                slot_pico_h = self._slot_de_item(ITEM_STONE_PICKAXE)
                if slot_pico_h < 0:
                    slot_pico_h = self._slot_de_item(ITEM_WOOD_PICKAXE)
                if slot_pico_h >= 0 and self._slot_equipado != slot_pico_h:
                    self._equipar_slot(slot_pico_h)
            mirando_h = self._mirar_a(hoja_p[0] + 0.5, hoja_p[2] + 0.5, hoja_p[1] + 0.5)
            if (mirando_h and ahora - self._farm_hoja_desde >= 0.9) or ahora - self._farm_hoja_desde > 1.0:
                self._enviar_accion_bloque(ACTION_START_BREAK, hoja_p)
                pkt_h = (bytes((PID_REMOVE_BLOCK,)) + belong(self.id_entidad or 0)
                         + struct.pack(">iiB", hoja_p[0], hoja_p[2], hoja_p[1]))
                self._enviar_paquete(pkt_h)
                self._farm_hoja_desde = ahora
            return
        if self._farm_fase in ("entregar", "esperar"):
            if not self._puede_usar_comandos():
                self._detener_loco()
                return
            jugador = self._jugadores.get(self.farm_usuario.lower())
            visible = jugador is not None and (ahora - jugador[4] <= 10.0 or math.hypot(jugador[1] - self.posicion[0], jugador[3] - self.posicion[2]) <= 25.0)
            if self._farm_soltando:
                if ahora >= self._farm_desde:
                    item_soltar, meta_soltar, cant = self._farm_soltando.pop(0)
                    self._soltar_item(item_soltar, meta_soltar, cant)
                    self._farm_desde = ahora + 0.4
                    if not self._farm_soltando:
                        self._farm_fase = "verificar_entrega"
                        self._farm_verificar_desde = ahora
                        self._entrega_desde = 0.0
                        self._farm_tpa_cuando = 0.0
                        self._registrar("Farm: materiales soltados, verificando aceptacion de %s" % self.farm_usuario)
                return
            if not visible:
                if getattr(self, "_farm_modo", "automatico") == "parcial" and self._farm_drop_id == BLOCK_LOG:
                    estado_p = getattr(self, "_farm_parcial_estado", "")
                    if estado_p == "":
                        self._farm_parcial_estado = "esperando_tpa"
                        self._farm_parcial_desde = ahora
                        self._farm_parcial_intentos = 0
                        estado_p = "esperando_tpa"
                    if estado_p == "esperando_tpa":
                        if self._farm_tpa_cuando == 0.0:
                            self._farm_tpa_cuando = ahora
                            self._farm_parcial_desde = ahora
                            self._enviar_texto("/tpa " + self.farm_usuario)
                            self._registrar("Farm parcial: TPA enviado a %s; esperando confirmacion (chat 'confirmo' o menu Bots V2)" % self.farm_usuario)
                        self._farm_parcial_estado = "esperando_confirmacion"
                        estado_p = "esperando_confirmacion"
                    if estado_p == "esperando_confirmacion":
                        if getattr(self, "_farm_parcial_confirmado", False):
                            self._farm_parcial_estado = "esperando_jugador"
                            self._farm_parcial_desde = ahora
                            self._registrar("Farm parcial: confirmacion recibida; esperando a %s cerca" % self.farm_usuario)
                        elif ahora - self._farm_parcial_desde > 60.0 and getattr(self, "_farm_parcial_intentos", 0) < 2:
                            self._farm_parcial_intentos = getattr(self, "_farm_parcial_intentos", 0) + 1
                            self._farm_parcial_estado = "esperando_tpa"
                            self._farm_tpa_cuando = 0.0
                            self._registrar("Farm parcial: sin confirmacion de %s; reintentando TPA (%d/3)" % (self.farm_usuario, self._farm_parcial_intentos + 1))
                        self._detener_loco()
                        return
                    if estado_p == "esperando_jugador":
                        if ahora - self._farm_parcial_desde > 25.0:
                            self._farm_parcial_confirmado = False
                            self._farm_parcial_estado = "esperando_confirmacion"
                            self._farm_parcial_desde = ahora
                            self._registrar("Farm parcial: %s confirmado pero no visible; sigo esperando confirmacion" % self.farm_usuario)
                        self._detener_loco()
                        return
                    self._detener_loco()
                    return
                if getattr(self, "_farm_spawn_cuando", 0.0) == 0.0:
                    self._farm_spawn_cuando = ahora
                    self._enviar_texto("/spawn")
                    self._registrar("Farm: usando /spawn para volver con %s" % self.farm_usuario)
                    self._detener_loco()
                    return
                if ahora - self._farm_spawn_cuando < 6.0:
                    self._detener_loco()
                    return
                if self._farm_tpa_cuando == 0.0 or ahora - self._farm_tpa_cuando > 30.0:
                    self._farm_tpa_cuando = ahora
                    self._enviar_texto("/tpa " + self.farm_usuario)
                    self._registrar("Farm: pidiendo teleport a %s con /tpa" % self.farm_usuario)
                if self._farm_tpa_cuando and ahora - self._farm_tpa_cuando < 20.0:
                    self._detener_loco()
                    return
                if self._entrega_desde == 0.0:
                    self._entrega_desde = ahora
                elif ahora - self._entrega_desde > 20.0:
                    self._registrar("Farm: %s no visible; espero cerca y sigo comprobando" % self.farm_usuario)
                    self._farm_fase = "esperar"
                    self._entrega_desde = ahora
                if self.ancla is not None:
                    if self._objetivo is None or ahora > self._limite_objetivo:
                        ang = random.uniform(0, 2 * math.pi)
                        dist = random.uniform(4.0, 15.0)
                        self._objetivo = (self.ancla[0] + math.cos(ang) * dist,
                                          self.ancla[1],
                                          self.ancla[2] + math.sin(ang) * dist)
                        self._limite_objetivo = ahora + 8.0
                    if self._seguir_camino(self._objetivo, llegada=0.8, parar=False):
                        self._objetivo = None
                return
            self._entrega_desde = 0.0
            if getattr(self, "_farm_modo", "automatico") == "parcial" and self._farm_drop_id == BLOCK_LOG and not self._farm_soltando:
                if getattr(self, "_farm_parcial_estado", "") == "":
                    self._farm_parcial_estado = "esperando_confirmacion"
                    self._farm_parcial_desde = ahora
                if not getattr(self, "_farm_parcial_confirmado", False):
                    if self._farm_parcial_estado != "esperando_confirmacion":
                        self._farm_parcial_estado = "esperando_confirmacion"
                        self._farm_parcial_desde = ahora
                    self._detener_loco()
                    return
                self._farm_parcial_estado = "entregando"
            if self._farm_fase == "esperar":
                self._farm_fase = "entregar"
                self._registrar("Farm: %s visible, voy a entregarle" % self.farm_usuario)
            destino = (jugador[1], jugador[2], jugador[3])
            if math.hypot(destino[0] - self.posicion[0], destino[2] - self.posicion[2]) > 25.0 and (self._farm_tpa_cuando == 0.0 or ahora - self._farm_tpa_cuando > 30.0):
                self._farm_tpa_cuando = ahora
                self._enviar_texto("/tpa " + self.farm_usuario)
                self._registrar("Farm: pidiendo teleport a %s con /tpa" % self.farm_usuario)
                return
            if math.hypot(destino[0] - self.posicion[0], destino[2] - self.posicion[2]) > 2.5:
                self._seguir_camino(destino, llegada=0.7)
            else:
                if not self._mirar_a(destino[0], destino[2], destino[1] + 1.2):
                    return
                self._farm_soltando = [(sid_i, meta_i, cnt_i) for sid_i, cnt_i, meta_i in self._inventario if sid_i == self._farm_drop_id and cnt_i > 0]
                if not self._farm_soltando:
                    self._farm_soltando = [(clave_rec[0], clave_rec[1], ct) for clave_rec, ct in sorted(self._farm_recogidos.items()) if ct > 0]
                if not self._farm_soltando:
                    self._farm_fase = "buscar"
                    return
                self._farm_drops_eids = {}
                self._farm_drops_aceptados = 0
                self._farm_drops_registrados = False
                self._farm_drops_total = sum(ct for _sid_d, _meta_d, ct in self._farm_soltando)
                self._farm_dejar_pos = self.posicion
                self._farm_desde = 0.0
            return
        troncos_vistos = max(self._contar_item(BLOCK_LOG), sum(valor_v for (sid_v, _meta_v), valor_v in getattr(self, "_farm_recolectados_total", {}).items() if sid_v == BLOCK_LOG))
        if self._farm_fase == "buscar" and self._farm_etapa == "madera" and troncos_vistos >= max(3, self.farm_cantidad):
            if not self._farm_madera_entregada:
                self._farm_fase = "entregar"
                self._entrega_desde = ahora
                self._farm_tpa_cuando = 0.0
                self._farm_spawn_cuando = 0.0
                self._registrar("Farm: madera lista (%d troncos), a entregar" % self._contar_item(BLOCK_LOG))
                return
            self._farm_fase = "craftear"
            self._farm_recolectados_total = {}
            self._farm_crafteo_pendiente = None
            self._farm_crafteo_intentos = 0
            self._registrar("Farm: madera lista (%d troncos), a craftear" % self._contar_item(BLOCK_LOG))
            return
        if self._farm_fase == "buscar" and self._farm_etapa == "piedra" and self._contar_item(ITEM_COBBLE) >= 3 and self._contar_item(ITEM_STONE_PICKAXE) < 1:
            self._farm_fase = "craftear_piedra"
            self._farm_crafteo_pendiente = None
            self._farm_crafteo_intentos = 0
            self._registrar("Farm: piedra lista (%d de cobble), a craftear el pico de piedra" % self._contar_item(ITEM_COBBLE))
            return
        if self._farm_fase == "buscar" and self._inventario and all(cnt_i > 0 for _sid_i, cnt_i, _meta_i in self._inventario):
            if self._farm_etapa == "madera" and self._contar_item(BLOCK_LOG) >= 3:
                self._farm_fase = "craftear"
                self._farm_crafteo_pendiente = None
                self._farm_crafteo_intentos = 0
                self._registrar("Farm: inventario lleno, a craftear para liberar espacio")
                return
            if total > 0:
                self._registrar("Farm: inventario lleno, a entregar")
                self._farm_entregar_lo_que_hay(ahora)
                return
        if self._farm_fase == "buscar" and self._farm_etapa == "piedra_entrega" and self.farm_cantidad > 0 and total >= self.farm_cantidad:
            self._farm_fase = "entregar"
            self._entrega_desde = ahora
            self._farm_tpa_cuando = 0.0
            self._farm_spawn_cuando = 0.0
            self._registrar("Farm: cantidad completa (%d), buscando a %s" % (total, self.farm_usuario))
            return
        if self._farm_fase == "verificar":
            if ahora - self._farm_desde > 1.5:
                if self._inventario:
                    clave_v = (self._farm_drop_id, self._farm_meta)
                    real_v = self._contar_item(self._farm_drop_id, self._farm_meta)
                    registrados_v = self._farm_recogidos.get(clave_v, 0)
                    if real_v == 0 and registrados_v > 0 and not any(sid_x > 0 for sid_x, _cnt_x, _meta_x in self._inventario):
                        real_v = registrados_v
                    if real_v != registrados_v:
                        self._registrar("Farm: inventario verificado %s: %d (registrados %d)" % (clave_v, real_v, registrados_v))
                        if real_v > 0:
                            self._farm_recogidos[clave_v] = real_v
                        elif clave_v in self._farm_recogidos:
                            del self._farm_recogidos[clave_v]
                self._farm_fase = "buscar"
            return
        if self._farm_fase == "verificar_entrega":
            if self._farm_dejar_pos is not None and math.hypot(self.posicion[0] - self._farm_dejar_pos[0], self.posicion[2] - self._farm_dejar_pos[2]) < 2.0:
                lado_v = (self._farm_dejar_pos[0] + 2.5, self._farm_dejar_pos[1], self._farm_dejar_pos[2] + 2.5)
                self._mover_a(lado_v, llegada=0.5)
            else:
                self._detener_loco()
            inventario_vacio = (not self._inventario) or self._contar_item(self._farm_drop_id) == 0
            jugador_v = self._jugadores.get(self.farm_usuario.lower())
            cerca_receptor = bool(self._farm_dejar_pos) and jugador_v is not None and ahora - jugador_v[4] <= 10.0 and math.hypot(jugador_v[1] - self._farm_dejar_pos[0], jugador_v[3] - self._farm_dejar_pos[2]) <= 3.0
            items_en_suelo = bool(self._farm_dejar_pos) and any(datos_i[3] == self._farm_drop_id and math.hypot(datos_i[0] - self._farm_dejar_pos[0], datos_i[2] - self._farm_dejar_pos[2]) <= 3.5 for datos_i in self._items_suelo.values())
            if ahora - self._farm_verificar_desde > 2.0 and inventario_vacio and not self._farm_drops_eids and not items_en_suelo and (self._farm_drops_aceptados >= self._farm_drops_total or (not self._farm_drops_registrados and cerca_receptor)):
                cantidad_aceptada = self._farm_drops_aceptados if self._farm_drops_registrados else self._farm_drops_total
                if self._farm_drop_id == BLOCK_LOG:
                    self._farm_madera_entregada = True
                    self._enviar_texto("/tell %s Te di %d troncos" % (self.farm_usuario, cantidad_aceptada))
                else:
                    self._enviar_texto("/tell %s Te di %d de cobble" % (self.farm_usuario, cantidad_aceptada))
                self._registrar("Farm: entrega verificada a %s (%d items aceptados)" % (self.farm_usuario, self._farm_drops_aceptados))
                self._farm_recogidos = {}
                self._farm_recolectados_total = {}
                self._farm_parcial_estado = ""
                self._farm_parcial_confirmado = False
                self._farm_parcial_intentos = 0
                self._farm_entrega_intentos = 0
                self._farm_drops_eids = {}
                self._farm_drops_aceptados = 0
                self._farm_drops_total = 0
                self._farm_fase = "buscar"
                return
            if ahora - self._farm_verificar_desde > 8.0 and not inventario_vacio:
                self._farm_entrega_intentos += 1
                if self._farm_entrega_intentos >= 3:
                    self._registrar("Farm: entrega pendiente de %s; sigo esperando cerca" % self.farm_usuario)
                    self._farm_fase = "esperar"
                    self._entrega_desde = ahora
                    self._farm_tpa_cuando = 0.0
                else:
                    self._registrar("Farm: entrega no confirmada aun; reintentando soltar")
                    self._farm_fase = "entregar"
                return
            if ahora - self._farm_verificar_desde > 30.0 and self._farm_drops_eids:
                self._registrar("Farm: materiales en el suelo junto a %s; espero a que los recoja" % self.farm_usuario)
                self._farm_verificar_desde = ahora - 20.0
            return
        if self._farm_fase in ("craftear", "craftear_piedra"):
            self._farm_crafteo_tick(ahora)
            return
        if self._farm_fase == "romper":
            if self._farm_bloque is not None:
                bx, by, bz = self._farm_bloque
                if self._farm_drop_id == ITEM_COBBLE:
                    slot_pico_r = self._slot_de_item(ITEM_STONE_PICKAXE)
                    if slot_pico_r < 0:
                        slot_pico_r = self._slot_de_item(ITEM_WOOD_PICKAXE)
                    if slot_pico_r >= 0 and self._slot_equipado != slot_pico_r:
                        self._equipar_slot(slot_pico_r)
                mirando = self._mirar_a(bx + 0.5, bz + 0.5, by + 0.5)
                duracion = (0.7 + ((abs(bx * 31 + by * 17 + bz * 13) % 10) * 0.04)) if self._farm_drop_id == ITEM_COBBLE else (0.8 + ((abs(bx * 31 + by * 17 + bz * 13) % 10) * 0.04))
                if (mirando and ahora - self._farm_desde > duracion) or ahora - self._farm_desde > duracion + 1.6:
                    dist_ojo = math.sqrt((bx + 0.5 - self.posicion[0]) ** 2 + (by + 0.5 - (self.posicion[1] + ALTURA_OJOS)) ** 2 + (bz + 0.5 - self.posicion[2]) ** 2)
                    if dist_ojo >= 5.5:
                        if self._farm_stands:
                            self._farm_stand = self._farm_stands.pop(0)
                            self._farm_desde = ahora
                            self._farm_fase = "ir"
                            self._registrar("Farm: sin alcance del tronco en %s (ojo %.1f); cambio de lado" % (self._farm_bloque, dist_ojo))
                        else:
                            self._farm_descartados.add(self._farm_bloque)
                            self._registrar("Farm: tronco fuera de alcance en %s; descartado" % (self._farm_bloque,))
                            self._farm_bloque = None
                            self._farm_stand = None
                            self._farm_fase = "buscar"
                        return
                    self._enviar_accion_bloque(ACTION_START_BREAK, self._farm_bloque)
                    self._farm_intentos += 1
                    pkt = (bytes((PID_REMOVE_BLOCK,)) + belong(self.id_entidad or 0)
                           + struct.pack(">iiB", bx, bz, by))
                    self._enviar_paquete(pkt)
                    self._troncos.pop(self._farm_bloque, None)
                    self._piedras.discard(self._farm_bloque)
                    self._farm_pendiente = self._farm_bloque
                    self._farm_rechazado = False
                    self._farm_fase = "confirmar"
                    self._farm_desde = ahora
            return
        if self._farm_fase == "confirmar":
            if (self._farm_rechazado and ahora - self._farm_desde > 0.5) or ahora - self._farm_desde > 2.2:
                era_rechazado = self._farm_rechazado
                self._farm_rechazado = False
                if self._farm_pendiente is not None and self._farm_intentos < 3:
                    pend = self._farm_pendiente
                    dist_ojo = math.sqrt((pend[0] + 0.5 - self.posicion[0]) ** 2 + (pend[1] + 0.5 - (self.posicion[1] + ALTURA_OJOS)) ** 2 + (pend[2] + 0.5 - self.posicion[2]) ** 2)
                    self._registrar("Farm: reintentando tronco en %s meta=%d (%d/3) pos=(%d,%d,%d) ojo=%.1f yaw=%.0f rech=%s inv=%s" % (pend, self._farm_meta, self._farm_intentos + 1, int(self.posicion[0]), int(self.posicion[1]), int(self.posicion[2]), dist_ojo, self.yaw, era_rechazado, self._inventario[:4]))
                    self._farm_bloque = pend
                    self._farm_pendiente = None
                    if self._farm_stands:
                        self._farm_stand = self._farm_stands.pop(0)
                        self._farm_fase = "ir"
                    else:
                        self._farm_fase = "romper"
                    self._farm_desde = ahora
                else:
                    if self._farm_pendiente is not None:
                        self._farm_descartados.add(self._farm_pendiente)
                        self._registrar("Farm: tronco no roto tras 3 intentos en %s; descartado" % (self._farm_pendiente,))
                    self._farm_pendiente = None
                    self._farm_bloque = None
                    self._farm_stand = None
                    self._farm_stands = []
                    self._farm_intentos = 0
                    self._farm_fase = "buscar"
            return
        if self._farm_fase == "recoger" and self._farm_bloque is not None:
            bx, by, bz = self._farm_bloque
            if self._farm_item_eid is None:
                mejor_item = None
                mejor_item_dist = None
                for eid_i, datos_i in self._items_suelo.items():
                    if datos_i[3] != self._farm_drop_id:
                        continue
                    dist_i = math.hypot(datos_i[0] - (bx + 0.5), datos_i[2] - (bz + 0.5))
                    if dist_i <= 10.0 and abs(datos_i[1] - by) <= 6.0 and (mejor_item_dist is None or dist_i < mejor_item_dist):
                        mejor_item_dist = dist_i
                        mejor_item = eid_i
                if mejor_item is not None:
                    self._farm_item_eid = mejor_item
            recogido = False
            if self._farm_item_ok:
                recogido = True
            elif self._farm_item_eid is not None and self._farm_item_eid not in self._items_suelo and ahora - self._farm_desde > 1.0:
                recogido = True
            if recogido:
                clave_rec = (self._farm_drop_id, self._farm_meta)
                self._farm_recogidos[clave_rec] = self._farm_recogidos.get(clave_rec, 0) + 1
                self._farm_recolectados_total[clave_rec] = self._farm_recolectados_total.get(clave_rec, 0) + 1
                self._registrar("Farm: tronco recogido en %s (%d/%d)" % ((bx, by, bz), sum(self._farm_recogidos.values()), self.farm_cantidad))
                self._farm_bloque = None
                self._farm_stand = None
                self._farm_item_eid = None
                self._farm_item_ok = False
                self._farm_fase = "verificar"
                self._farm_desde = ahora
                return
            llego_rec = False
            if self._farm_item_eid is not None and self._farm_item_eid in self._items_suelo:
                datos_i = self._items_suelo[self._farm_item_eid]
                if ahora - self._farm_desde >= 3.0:
                    lados = ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1))
                    desvio_x, desvio_z = lados[self._farm_recogida_paso % len(lados)]
                    meta_x = int(math.floor(datos_i[0])) + desvio_x + 0.5
                    meta_z = int(math.floor(datos_i[2])) + desvio_z + 0.5
                else:
                    meta_x = datos_i[0]
                    meta_z = datos_i[2]
                destino_rec = (meta_x, datos_i[1], meta_z)
                llego_rec = self._seguir_camino(destino_rec, llegada=0.55, parar=False)
                if llego_rec and ahora - self._farm_desde >= 2.0:
                    self._farm_recogida_paso += 1
            else:
                piso = self._piso_en(bx + 0.5, bz + 0.5)
                destino_rec = (bx + 0.5, piso if piso is not None else float(by), bz + 0.5)
                llego_rec = self._seguir_camino(destino_rec, llegada=0.55)
            if llego_rec and self._farm_item_eid is None and ahora - self._farm_desde > 1.0:
                clave_rec = (self._farm_drop_id, self._farm_meta)
                self._farm_recogidos[clave_rec] = self._farm_recogidos.get(clave_rec, 0) + 1
                self._farm_recolectados_total[clave_rec] = self._farm_recolectados_total.get(clave_rec, 0) + 1
                self._registrar("Farm: tronco recogido en %s (%d/%d)" % ((bx, by, bz), sum(self._farm_recogidos.values()), self.farm_cantidad))
                self._farm_bloque = None
                self._farm_stand = None
                self._farm_fase = "verificar"
                self._farm_desde = ahora
                return
            if self._farm_item_eid is not None and self._farm_item_eid in self._items_suelo:
                datos_p = self._items_suelo[self._farm_item_eid]
                dist_obj = math.hypot(datos_p[0] - self.posicion[0], datos_p[2] - self.posicion[2])
            else:
                dist_obj = math.hypot(bx + 0.5 - self.posicion[0], bz + 0.5 - self.posicion[2])
            if self._farm_recogida_mejor is None or dist_obj < self._farm_recogida_mejor - 0.3:
                self._farm_recogida_mejor = dist_obj
                self._farm_desde = ahora
            if ahora - self._farm_desde > 6.5 or ahora - getattr(self, "_farm_recogida_inicio", ahora) > 25.0:
                if self._farm_hoja_pos is None and getattr(self, "_farm_obstruccion_fallos", 0) < getattr(self, "_farm_obstruccion_max", 2):
                    bloque_rescate = self._hoja_bloqueante()
                    if bloque_rescate is not None:
                        self._farm_hoja_pos = bloque_rescate
                        self._farm_hoja_desde = ahora
                        self._farm_obstruccion_pos = bloque_rescate
                        self._farm_obstruccion_inicio = ahora
                        self._farm_desde = ahora
                        self._farm_recogida_inicio = ahora
                        self._farm_recogida_mejor = None
                        self._farm_prog_desde = 0.0
                        if bloque_rescate in getattr(self, "_tierras", set()):
                            self._registrar("Farm: rompiendo tierra que estorba en %s" % (bloque_rescate,))
                        elif bloque_rescate in self._piedras:
                            self._registrar("Farm: rompiendo piedra que estorba en %s" % (bloque_rescate,))
                        elif bloque_rescate in self._troncos:
                            self._registrar("Farm: rompiendo madera que estorba en %s" % (bloque_rescate,))
                        elif bloque_rescate in self._hojas:
                            self._registrar("Farm: rompiendo hojas que estorban en %s" % (bloque_rescate,))
                        else:
                            self._registrar("Farm: rompiendo bloque que estorba en %s" % (bloque_rescate,))
                        return
                if self._farm_item_eid is not None and self._farm_item_eid in self._items_suelo:
                    self._registrar("Farm: el tronco queda en el suelo en %s; sigo" % ((bx, by, bz),))
                else:
                    self._registrar("Farm: tronco no recogido en %s; sigo" % ((bx, by, bz),))
                self._farm_bloque = None
                self._farm_stand = None
                self._farm_item_eid = None
                self._farm_item_ok = False
                self._farm_fase = "buscar"
            return
        if self._farm_fase == "ir" and self._farm_stand is not None:
            if self._seguir_camino(self._farm_stand):
                if self._farm_bloque is None:
                    self._farm_stand = None
                    self._farm_fase = "buscar"
                    return
                bx, by, bz = self._farm_bloque
                dist_bloque = math.sqrt((bx + 0.5 - self.posicion[0]) ** 2 + (by + 0.5 - (self.posicion[1] + ALTURA_OJOS)) ** 2 + (bz + 0.5 - self.posicion[2]) ** 2)
                if self._farm_drop_id == ITEM_COBBLE:
                    slot_pico = self._slot_de_item(ITEM_STONE_PICKAXE)
                    if slot_pico < 0:
                        slot_pico = self._slot_de_item(ITEM_WOOD_PICKAXE)
                    if slot_pico >= 0 and self._slot_equipado != slot_pico:
                        self._equipar_slot(slot_pico)
                if dist_bloque < 5.5:
                    self._farm_fase = "romper"
                    self._farm_desde = ahora
                    for dx_h, dz_h in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        hoja_vecina = (bx + dx_h, by, bz + dz_h)
                        if hoja_vecina in self._hojas and self._farm_hoja_pos is None:
                            self._farm_hoja_pos = hoja_vecina
                            self._farm_hoja_desde = ahora
                            self._registrar("Farm: apartando hojas en %s" % (hoja_vecina,))
                            break
                elif self._farm_stands:
                    self._farm_stand = self._farm_stands.pop(0)
                    self._farm_desde = ahora
                    self._registrar("Farm: buscando otro lado del tronco en %s" % (self._farm_bloque,))
                else:
                    self._farm_descartados.add(self._farm_bloque)
                    self._registrar("Farm: tronco fuera de alcance en %s; descartado" % (self._farm_bloque,))
                    self._farm_bloque = None
                    self._farm_stand = None
                    self._farm_fase = "buscar"
            elif ahora - self._farm_desde > getattr(self, "_farm_limite_ir", 18.0):
                if self._farm_bloque is not None:
                    self._farm_descartados.add(self._farm_bloque)
                    self._registrar("Farm: sin llegar al tronco en %s; descartado" % (self._farm_bloque,))
                self._farm_bloque = None
                self._farm_stand = None
                self._farm_stands = []
                self._farm_fase = "buscar"
            return
        columnas = {}
        px_, _py, pz_ = self.posicion
        if self._farm_drop_id == ITEM_COBBLE:
            # Script creado por Toki | @Toki-2626 en youtube
            candidatas_p = []
            for radio_p in (24, 64, 160):
                candidatas_p = [pp for pp in self._piedras_cercanas(radio_p, px_, pz_)
                                if pp not in self._farm_descartados]
                if candidatas_p:
                    break
            fuentes_farm = [(pos_p, 0) for pos_p in candidatas_p]
        else:
            fuentes_farm = list(self._troncos.items())
        for bloque, meta in fuentes_farm:
            if bloque in self._farm_descartados:
                continue
            columnas.setdefault((bloque[0], bloque[2]), []).append((bloque, meta))
        mejor = None
        mejor_meta = 0
        mejor_stands = []
        mejor_dist = None
        for columna, lista in columnas.items():
            lista.sort(key=lambda item: item[0][1])
            bloque_bajo, meta_bajo = lista[0]
            bx, bz = columna
            if math.hypot(bx + 0.5 - self._spawn_xz[0], bz + 0.5 - self._spawn_xz[1]) <= 16.5:
                continue
            stands = []
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                sx, sz = bx + dx, bz + dz
                suelo = self._pisos.get((sx, sz))
                if suelo is None:
                    continue
                pies_y = float(suelo + 1)
                if (sx, int(pies_y), sz) in self._troncos or (sx, int(pies_y), sz) in self._hojas or (sx, int(pies_y), sz) in self._piedras:
                    continue
                if (sx, int(pies_y) + 1, sz) in self._troncos or (sx, int(pies_y) + 1, sz) in self._hojas or (sx, int(pies_y) + 1, sz) in self._piedras:
                    continue
                if bloque_bajo[1] < pies_y - 1 or bloque_bajo[1] > pies_y + 5:
                    continue
                obstaculos = 0
                for nx, nz in ((sx - 1, sz), (sx + 1, sz), (sx, sz - 1), (sx, sz + 1)):
                    if (nx, int(pies_y), nz) in self._troncos or (nx, int(pies_y), nz) in self._hojas or (nx, int(pies_y), nz) in self._piedras or (nx, int(pies_y) + 1, nz) in self._troncos or (nx, int(pies_y) + 1, nz) in self._hojas or (nx, int(pies_y) + 1, nz) in self._piedras:
                        obstaculos += 1
                stands.append((obstaculos, math.hypot(sx + 0.5 - px_, sz + 0.5 - pz_), (sx + 0.5, pies_y, sz + 0.5)))
            if not stands:
                continue
            stands.sort(key=lambda item: (item[0], item[1]))
            obstaculos_col = stands[0][0]
            stands = [item[2] for item in stands]
            dist_col = math.hypot(bx + 0.5 - px_, bz + 0.5 - pz_) + obstaculos_col * 4.0
            if mejor_dist is None or dist_col < mejor_dist:
                mejor_dist = dist_col
                mejor = bloque_bajo
                mejor_meta = meta_bajo
                mejor_stands = stands
        if mejor is not None:
            self._farm_bloque = mejor
            self._farm_meta = mejor_meta
            self._farm_stand = mejor_stands[0]
            self._farm_stands = mejor_stands[1:]
            self._farm_intentos = 0
            self._farm_fase = "ir"
            self._farm_desde = ahora
            self._farm_limite_ir = 14.0 + mejor_dist * 0.45
            self._farm_prog_desde = 0.0
            self._registrar("Farm: yendo a %s en %s" % (("la piedra" if self._farm_drop_id == ITEM_COBBLE else "al tronco"), mejor))
            return
        if self._farm_fase == "buscar" and self._farm_drop_id == ITEM_COBBLE:
            if self._farm_mina_obj is not None and self._farm_mina_obj not in self._piedras:
                self._farm_mina_col = None
                self._farm_mina_obj = None
            if self._farm_mina_col is None:
                mejor_piedra = None
                mejor_piedra_puntos = None
                for pos_piedra in self._piedras_cercanas(48, self.posicion[0], self.posicion[2]):
                    if pos_piedra in self._farm_descartados:
                        continue
                    piso_piedra = self._pisos.get((pos_piedra[0], pos_piedra[2]))
                    if piso_piedra is None:
                        continue
                    profundidad_p = (piso_piedra + 1) - pos_piedra[1]
                    if profundidad_p < 2 or profundidad_p > 9:
                        continue
                    if any((pos_piedra[0], yy_p, pos_piedra[2]) in self._aguas for yy_p in range(pos_piedra[1] + 1, piso_piedra + 1)):
                        continue
                    puntos_piedra = math.hypot(pos_piedra[0] + 0.5 - self.posicion[0], pos_piedra[2] + 0.5 - self.posicion[2]) + profundidad_p
                    if mejor_piedra_puntos is None or puntos_piedra < mejor_piedra_puntos:
                        mejor_piedra_puntos = puntos_piedra
                        mejor_piedra = pos_piedra
                if mejor_piedra is not None:
                    self._farm_mina_col = (mejor_piedra[0], mejor_piedra[2])
                    self._farm_mina_obj = mejor_piedra
                    self._farm_mina_desde = ahora
                    self._registrar("Farm: sin piedra en superficie, minando abajo hacia %s" % (mejor_piedra,))
            if self._farm_mina_col is not None:
                mina_x, mina_z = self._farm_mina_col
                if ahora - self._farm_mina_desde > 30.0:
                    if self._farm_mina_obj is not None:
                        self._farm_descartados.add(self._farm_mina_obj)
                    self._registrar("Farm: mina sin exito en %s; sigo buscando" % (self._farm_mina_obj,))
                    self._farm_mina_col = None
                    self._farm_mina_obj = None
                    return
                piso_mina = self._piso_en(mina_x + 0.5, mina_z + 0.5)
                en_columna = int(math.floor(self.posicion[0])) == mina_x and int(math.floor(self.posicion[2])) == mina_z
                if not en_columna:
                    if piso_mina is not None:
                        self._seguir_camino((mina_x + 0.5, piso_mina, mina_z + 0.5), llegada=0.35)
                    return
                if self._farm_mina_obj is not None and self._farm_mina_obj[1] >= int(math.floor(self.posicion[1])) - 1:
                    slot_pico_m = self._slot_de_item(ITEM_STONE_PICKAXE)
                    if slot_pico_m < 0:
                        slot_pico_m = self._slot_de_item(ITEM_WOOD_PICKAXE)
                    if slot_pico_m >= 0 and self._slot_equipado != slot_pico_m:
                        self._equipar_slot(slot_pico_m)
                    self._farm_bloque = self._farm_mina_obj
                    self._farm_stand = self.posicion
                    self._farm_stands = []
                    self._farm_intentos = 0
                    self._farm_mina_col = None
                    self._farm_mina_obj = None
                    self._farm_fase = "romper"
                    self._farm_desde = ahora
                    return
                bloque_abajo = (mina_x, int(math.floor(self.posicion[1])) - 1, mina_z)
                if bloque_abajo in self._tierras or bloque_abajo in self._otros_solidos or bloque_abajo in self._piedras:
                    if self._farm_hoja_pos is None:
                        self._farm_hoja_pos = bloque_abajo
                        self._farm_hoja_desde = ahora
                        self._farm_obstruccion_pos = bloque_abajo
                        self._farm_obstruccion_inicio = ahora
                        self._registrar("Farm: minando abajo en %s" % (bloque_abajo,))
                    return
                destino_abajo = (mina_x + 0.5, piso_mina if piso_mina is not None else self.posicion[1] - 1.0, mina_z + 0.5)
                self._seguir_camino(destino_abajo, llegada=0.55, parar=False)
                return
        if self.ancla is None:
            return
        if self._objetivo is None or ahora > self._limite_objetivo:
            ang = random.uniform(0, 2 * math.pi)
            dist = random.uniform(4.0, 20.0)
            self._objetivo = (self.ancla[0] + math.cos(ang) * dist, self.ancla[1], self.ancla[2] + math.sin(ang) * dist)
            self._limite_objetivo = ahora + 8.0
        if self._seguir_camino(self._objetivo, llegada=0.8, parar=False):
            self._objetivo = None

    # Script creado por Toki | @Toki-2626 en youtube
    def pedir_cambio_skin(self, bytes_skin, nombre_skin, fuente_skin):
        self.bytes_skin = bytes_skin
        self.nombre_skin = nombre_skin
        self.fuente_skin = fuente_skin
        self._evento_reinicio.set()

    # Script creado por Toki | @Toki-2626 en youtube
    def pedir_salida(self):
        self._evento_salida.set()

    # Script creado por Toki | @Toki-2626 en youtube
    def _escribir_telemetria(self):
        try:
            datos_t = {
                "bot": self.nombre_usuario,
                "ts": time.time(),
                "fase": self._farm_fase,
                "etapa": self._farm_etapa,
                "posicion": [round(self.posicion[0], 2), round(self.posicion[1], 2), round(self.posicion[2], 2)] if self.posicion is not None else None,
                "inventario": [[int(sid_t), int(cnt_t), int(meta_t)] for sid_t, cnt_t, meta_t in self._inventario],
                "recogidos": {"%d:%d" % (clave_t[0], clave_t[1]): int(valor_t) for clave_t, valor_t in self._farm_recogidos.items()},
            }
            ruta_t = os.path.join(os.path.dirname(os.path.abspath(__file__)), "telemetria_bots.jsonl")
            with open(ruta_t, "a", encoding="utf-8") as f_t:
                f_t.write(json.dumps(datos_t) + "\n")
        except Exception:
            pass

# Script creado por Toki | @Toki-2626 en youtube
    def _enviar_texto(self, message):
        self._enviar_paquete(build_text_chat(self.nombre_usuario, message))

# Script creado por Toki | @Toki-2626 en youtube
    def _panel_bot_listo(self):
        if self._muerto or self.estado != STATE_SPAWNED or self.id_entidad is None or self.socket is None:
            return False
        if self._captcha_bloquea():
            return False
        if not (self._autenticado or getattr(self, "_sin_auth_plugin", False)):
            if self._auth_enviado is None or not self.auth_enviado:
                return False
            if not self._puede_usar_comandos():
                return False
        return True

# Script creado por Toki | @Toki-2626 en youtube
    def enviar_texto_panel(self, message):
        if self.estado in (STATE_FAILED, STATE_DISCONNECTED) or self.evento_parada.is_set() or self._evento_salida.is_set():
            return "offline"
        with self._candado_panel:
            ahora = time.monotonic()
            if (not self._panel_pendientes and self._panel_bot_listo()
                    and ahora >= self._panel_siguiente):
                self._enviar_texto(message)
                self._panel_siguiente = ahora + INTERVALO_MIN_MENSAJE
                return "sent"
            self._panel_pendientes.append((message, ahora))
            del self._panel_pendientes[:-50]
        return "queued"

# Script creado por Toki | @Toki-2626 en youtube
    def _procesar_panel_pendientes(self):
        if not self._panel_pendientes:
            return
        with self._candado_panel:
            if not self._panel_pendientes:
                return
            ahora = time.monotonic()
            if ahora < self._panel_siguiente or not self._panel_bot_listo():
                return
            mensaje, _creado = self._panel_pendientes.pop(0)
            self._enviar_texto(mensaje)
            self._panel_siguiente = ahora + INTERVALO_MIN_MENSAJE
        self._registrar(traducir("panel_queued_sent", text=mensaje))

    # Script creado por Toki | @Toki-2626 en youtube
    def _esperar_sin_conexion(self, want_id, timeout_s):
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline and not self.evento_parada.is_set():
            data = self._recibir_datagrama()
            if data is None:
                continue
            if data and data[0] == want_id:
                return data
            if data and 0x80 <= data[0] <= 0x8F:
                self._procesar_datagrama(data)
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _esperar_interno(self, want_id, timeout_s):
        deadline = time.monotonic() + timeout_s
        checked = 0
        while time.monotonic() < deadline and not self.evento_parada.is_set():
            while checked < len(self.buzon_interno):
                buf = self.buzon_interno[checked]
                checked += 1
                if buf and buf[0] == want_id:
                    return buf
            data = self._recibir_datagrama()
            if data is not None:
                self._procesar_datagrama(data)
            self._enviar_acks()
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _conectar_raknet(self):
        self.estado = STATE_RAKNET
        if not self.modo_normal:
            ping_id = random.getrandbits(63)
            self._enviar_crudo(bytes((ID_UNCONNECTED_PING,)) + belong(ping_id) + MAGIC)
            pong = self._esperar_sin_conexion(ID_UNCONNECTED_PONG, 3.0)
            if pong is not None:
                try:
                    off = 1 + 8 + 8 + 16
                    name_raw, _ = leer_texto(pong, off)
                    self._registrar("Pong del servidor: " + name_raw.decode("utf-8", "replace")[:160])
                except Exception:
                    self._registrar("Pong del servidor recibido")
            else:
                self._registrar("Sin respuesta a UnconnectedPing (se continúa con OpenConnection)")

        req1 = bytes((ID_OPEN_CONN_REQ1,)) + MAGIC + bytes((RAKNET_PROTOCOL,))
        req1 = req1 + b"\x00" * (1200 - len(req1))
        reply1 = None
        for _attempt in range(3):
            self._enviar_crudo(req1)
            reply1 = self._esperar_sin_conexion(ID_OPEN_CONN_REPLY1, 3.0)
            if reply1 is not None:
                break
        if reply1 is None:
            self._fallar("sin OPEN_CONNECTION_REPLY_1 (¿IP/puerto correctos? ¿servidor escuchando UDP?)")
            return False

        req2 = (bytes((ID_OPEN_CONN_REQ2,)) + MAGIC
                + codificar_direccion(self.ip_servidor, self.puerto_servidor)
                + be16(self.mtu) + belong(self.id_raknet))
        reply2 = None
        for _attempt in range(3):
            self._enviar_crudo(req2)
            reply2 = self._esperar_sin_conexion(ID_OPEN_CONN_REPLY2, 3.0)
            if reply2 is not None:
                break
        if reply2 is None:
            self._fallar("sin OPEN_CONNECTION_REPLY_2")
            return False
        try:
            self.mtu = min(read_be16(reply2, 1 + 16 + 8 + 7), 1432)
        except Exception:
            pass
        self._registrar("RakNet abierto (MTU %d, serverID OK)" % self.mtu)

        self._ping_inicial = int(time.time() * 1000)
        connect_buf = bytes((ID_CLIENT_CONNECT,)) + belong(self.id_raknet) \
            + belong(self._ping_inicial) + b"\x00"
        srv_hs = None
        for _attempt in range(3):
            self._enviar_encapsulado(connect_buf, REL_RELIABLE_ORDERED)
            srv_hs = self._esperar_interno(ID_SERVER_HANDSHAKE, 3.0)
            if srv_hs is not None:
                break
        if srv_hs is None:
            self._fallar("sin SERVER_HANDSHAKE tras CLIENT_CONNECT")
            return False

        addrs = codificar_direccion(self.ip_servidor, self.puerto_servidor)
        for _i in range(9):
            addrs += codificar_direccion("0.0.0.0", 0)
        handshake_buf = (bytes((ID_CLIENT_HANDSHAKE,)) + addrs
                         + belong(self._ping_inicial) + belong(self._pong_recibido))
        self._enviar_encapsulado(handshake_buf, REL_RELIABLE_ORDERED)
        self.estado = STATE_CONNECTED
        self._registrar("RakNet CONNECTED (sesión abierta en el servidor)")
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    # Script creado por Toki | @Toki-2626 en youtube
    def ejecutar(self):
        while not self.evento_parada.is_set() and not self._evento_salida.is_set():
            self._ejecutar_sesion()
            if self._evento_reinicio.is_set():
                self._evento_reinicio.clear()
                time.sleep(3.0 + random.uniform(0, 2.0))
                continue
            break

    # Script creado por Toki | @Toki-2626 en youtube
    def _ejecutar_sesion(self):
        self._reiniciar_sesion()
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.socket.settimeout(0.05)
            self.socket.connect((self.ip_servidor, self.puerto_servidor))
            self._registrar(traducir("log_connecting"))
            if not self._conectar_raknet():
                return
            if self.evento_parada.is_set():
                return
            login = build_login_packet(self.nombre_usuario, self.uuid,
                                       self.id_aleatorio,
                                       "%s:%d" % (self.ip_servidor, self.puerto_servidor), self.bytes_skin)
            self.estado = STATE_LOGIN_SENT
            self._registrar(traducir("skin_log", name=self.nombre_skin, source=self.fuente_skin))
            self._enviar_paquete(login)
            self._registrar(traducir("log_login_sent", proto=MC_PROTOCOL))
            login_deadline = time.monotonic() + 15.0
            try:
                self.socket.setblocking(False)
            except OSError:
                pass
            while not self.evento_parada.is_set() and not self._evento_reinicio.is_set() \
                    and not self._evento_salida.is_set() \
                    and self.estado not in (STATE_FAILED, STATE_DISCONNECTED):
                ahora_loop = time.monotonic()
                sig_l = getattr(self, "_siguiente_movimiento", 0.0)
                if sig_l > ahora_loop:
                    espera_l = min(0.05, sig_l - ahora_loop)
                else:
                    espera_l = 0.02
                try:
                    listos_l, _, _ = select.select([self.socket], [], [], espera_l)
                except (OSError, ValueError):
                    listos_l = []
                if listos_l:
                    self._drenar_datagramas(32)
                self._enviar_acks()
                self._reenviar_viejos()
                self._comprobar_repeticiones()
                self._procesar_panel_pendientes()
                self._mover_bot()
                now = time.monotonic()
                if now - self._ultimo_ping >= 4.0:
                    self._ultimo_ping = now
                    self._enviar_encapsulado(bytes((ID_PING,)) + belong(int(now * 1000)),
                                            REL_UNRELIABLE)
                if self.estado == STATE_LOGIN_SENT and now > login_deadline:
                    self._fallar("sin LOGIN_SUCCESS en 15s tras enviar LoginPacket")
                    break
                if self.estado in (STATE_LOGIN_OK, STATE_IN_WORLD) \
                        and self.login_ok_el is not None \
                        and now - self.login_ok_el > self.espera_spawn \
                        and self.estado != STATE_SPAWNED:
                    self._fallar("sin PLAYER_SPAWN en %ds (¿chunks no enviados?)" % self.espera_spawn)
                    break
        except KeyboardInterrupt:
            pass
        except Exception as exc:
            self._fallar("%s: %s" % (type(exc).__name__, exc))
        finally:
            self.cerrar_bien()

    # Script creado por Toki | @Toki-2626 en youtube
    def cerrar_bien(self):
        if self.socket is None:
            if self.estado != STATE_FAILED:
                self.estado = STATE_DISCONNECTED
            return
        try:
            if self.estado not in (STATE_FAILED, STATE_DISCONNECTED):
                try:
                    self._enviar_paquete(bytes((PID_DISCONNECT,)) + bytes_texto(b""))
                except Exception:
                    pass
                try:
                    self._enviar_encapsulado(bytes((ID_CLIENT_DISCONNECT,)), REL_UNRELIABLE)
                except Exception:
                    pass
                time.sleep(0.15)
        finally:
            try:
                self.socket.close()
            except Exception:
                pass
            self.socket = None
            if self.estado != STATE_FAILED:
                self.estado = STATE_DISCONNECTED




CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcbot_config.json")
DEFAULT_CONFIG = {"ip": "127.0.0.1", "port": 19132, "count": 1, "message": None,
                  "veces": 1, "delay": 1.0, "bot_name": "Tokito", "owner": "",
                  "mode": "normal", "lang": "", "money_command": "",
                  "money_user": "", "money_amount": 0}

KNOWN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcbot_known.json")


# Script creado por Toki | @Toki-2626 en youtube
def cargar_conocidos():
    try:
        with open(KNOWN_FILE, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


# Script creado por Toki | @Toki-2626 en youtube
def guardar_conocidos(known):
    tmp = KNOWN_FILE + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(known, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, KNOWN_FILE)
    except Exception:
        pass


# Script creado por Toki | @Toki-2626 en youtube
def generar_nombres(base, count, rng=None):
    rng = rng or random
    names = []
    if str(base).strip().casefold() == "random":
        letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        alfabeto = letras + "0123456789"
        vistos = set()
        while len(names) < count:
            cand = rng.choice(letras) + "".join(rng.choice(alfabeto) for _ in range(5))
            if cand.casefold() not in vistos:
                vistos.add(cand.casefold())
                names.append(cand)
        return names
    while len(names) < count:
        cand = "%s%d" % (base, rng.randint(1000, 9999))
        if cand not in names:
            names.append(cand)
    return names


# Script creado por Toki | @Toki-2626 en youtube
def elegir_auth(name, conocidos_servidor):
    entry = (conocidos_servidor or {}).get(name, {})
    try:
        spawns = int(entry.get("spawns", 0))
    except Exception:
        spawns = 0
    return LOGIN_COMMAND if spawns >= 1 else REGISTER_COMMAND
SPAWN_TIMEOUT = 90


# Script creado por Toki | @Toki-2626 en youtube
def cargar_recordado():
    cfg = dict(DEFAULT_CONFIG)
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict):
            for key in cfg:
                if key in data:
                    cfg[key] = data[key]
    except Exception:
        pass
    return cfg


# Script creado por Toki | @Toki-2626 en youtube
def guardar_recordado(cfg):
    tmp = CONFIG_FILE + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, CONFIG_FILE)
    except Exception:
        pass


# Script creado por Toki | @Toki-2626 en youtube
def _etiqueta(text, default_text):
    marca = col("  ▸ " + text, "1;36")
    if default_text is None or default_text == "":
        return marca + col(" › ", "1;36")
    return marca + col(" [%s]" % default_text, "1;33") + col(" › ", "1;36")


# Script creado por Toki | @Toki-2626 en youtube
def pedir_ip(default):
    while True:
        value = input(_etiqueta(traducir("prompt_ip"), default)).strip() or (default or "")
        resolved = None
        try:
            resolved = str(ipaddress.IPv4Address(value))
        except Exception:
            if re.fullmatch(r"[A-Za-z0-9]([A-Za-z0-9\-\.]*[A-Za-z0-9])?", value or ""):
                try:
                    resolved = socket.gethostbyname(value)
                except Exception:
                    resolved = None
        if resolved:
            return value, resolved
        print("  " + col(traducir("invalid_ip"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_puerto(default):
    while True:
        raw = input(_etiqueta(traducir("prompt_port"), default)).strip() \
            or (str(default) if default is not None else "")
        try:
            value = int(raw)
        except Exception:
            value = -1
        if 1 <= value <= 65535:
            return value
        print("  " + col(traducir("invalid_port"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_cantidad(default, clave="prompt_count"):
    while True:
        raw = input(_etiqueta(traducir(clave), default)).strip() \
            or (str(default) if default is not None else "")
        try:
            value = int(raw)
        except Exception:
            value = -1
        if 1 <= value <= MAX_BOTS_HARD_LIMIT:
            return value
        print("  " + col(traducir("invalid_count", max=MAX_BOTS_HARD_LIMIT), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_nombre(default):
    while True:
        raw = input(_etiqueta(traducir("prompt_bot_name"), default)).strip() or (default or "")
        if re.fullmatch(r"[A-Za-z0-9_]{1,11}", raw or ""):
            return raw
        print("  " + col(traducir("invalid_name"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_mensaje(default):
    label_default = default if default else traducir("opt_no")
    while True:
        raw = input(_etiqueta(traducir("prompt_message"), label_default)).strip()
        if raw == "":
            return default
        if raw.casefold() in ("no", "não", "nein", "non"):
            return None
        if len(raw) > 500:
            print("  " + col(traducir("invalid_message_long"), "1;31"))
            continue
        return raw


# Script creado por Toki | @Toki-2626 en youtube
def formatear_delay(value):
    return "%g" % float(value)


# Script creado por Toki | @Toki-2626 en youtube
def pedir_veces(default):
    label_default = traducir("sum_times_infinite").split(" ")[0] if default is None else default
    while True:
        raw = input(_etiqueta(traducir("prompt_times"), label_default)).strip()
        if raw == "":
            return default
        if raw.casefold() in ("indefinido", "indefinidamente", "infinito",
                              "infinite", "inf", "\u221e"):
            return None
        try:
            value = int(raw)
        except Exception:
            value = -1
        if value >= 0:
            return value
        print("  " + col(traducir("invalid_times"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_delay(default):
    while True:
        label_default = formatear_delay(default) if default is not None else None
        raw = input(_etiqueta(traducir("prompt_delay"), label_default)).strip()
        if raw == "" and default is not None:
            raw = str(default)
        try:
            value = float(raw)
        except Exception:
            value = -1.0
        if value < 0:
            print("  " + col(traducir("invalid_delay"), "1;31"))
            continue
        return value


# Script creado por Toki | @Toki-2626 en youtube
def pedir_usuario_farm():
    while True:
        raw = input(_etiqueta(traducir("prompt_farm_user"), None)).strip()
        if re.fullmatch(r"[A-Za-z0-9_]{1,20}", raw or ""):
            return raw
        print("  " + col(traducir("farm_invalid_user"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_material_farm():
    print(col(traducir("prompt_farm_material"), "1;36"))
    print("1. " + traducir("farm_material_wood"))
    while True:
        raw = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
        if raw == "1":
            return traducir("farm_material_wood")
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_cantidad_farm():
    while True:
        raw = input(_etiqueta(traducir("prompt_farm_amount"), None)).strip()
        try:
            value = int(raw)
        except Exception:
            value = 0
        if value > 0:
            return value
        print("  " + col(traducir("farm_invalid_amount"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
def normalizar_comando_pago(raw):
    if not isinstance(raw, str):
        return None
    base = raw.strip()
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in base):
        return None
    valor = re.sub(r"\s+", " ", base.lstrip("/").strip())
    if not valor or len(valor) > 50:
        return None
    return valor


# Script creado por Toki | @Toki-2626 en youtube
def construir_comando_pago(comando, usuario, cantidad):
    cmd = normalizar_comando_pago(comando)
    if cmd is None:
        raise ValueError("comando")
    if not re.fullmatch(r"[A-Za-z0-9_]{1,20}", str(usuario or "")):
        raise ValueError("usuario")
    try:
        monto = int(cantidad)
    except Exception:
        raise ValueError("cantidad")
    if monto <= 0:
        raise ValueError("cantidad")
    return "/%s %s %d" % (cmd, usuario, monto)


# Script creado por Toki | @Toki-2626 en youtube
def pedir_comando_pago(default):
    default_n = normalizar_comando_pago(default) if default else None
    while True:
        raw = input(_etiqueta(traducir("prompt_money_command"), default_n)).strip()
        if raw == "" and default_n:
            return default_n
        cmd = normalizar_comando_pago(raw)
        if cmd:
            return cmd
        print("  " + col(traducir("invalid_money_command"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_usuario_pago(default):
    default_v = default if re.fullmatch(r"[A-Za-z0-9_]{1,20}", str(default or "")) else None
    while True:
        raw = input(_etiqueta(traducir("prompt_money_user"), default_v)).strip()
        if raw == "" and default_v:
            return default_v
        if re.fullmatch(r"[A-Za-z0-9_]{1,20}", raw or ""):
            return raw
        print("  " + col(traducir("invalid_money_user"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_cantidad_pago(default):
    try:
        default_v = int(default)
    except Exception:
        default_v = 0
    if default_v <= 0:
        default_v = None
    while True:
        raw = input(_etiqueta(traducir("prompt_money_amount"), default_v)).strip()
        if raw == "" and default_v is not None:
            return default_v
        try:
            value = int(raw)
        except Exception:
            value = 0
        if value > 0:
            return value
        print("  " + col(traducir("invalid_money_amount"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def limpiar_pantalla():
    if sys.stdout.isatty():
        print("\033[2J\033[H", end="", flush=True)


# Script creado por Toki | @Toki-2626 en youtube
def mostrar_banner():
    print(col("╔════════════════════════════════════╗", "1;36"))
    print(col("║", "1;36") + col("          MCBOT PE 0.15.10          ", "1;35")
          + col("║", "1;36"))
    print(col("║", "1;36") + col("             TOKITO                 ", "1;32")
          + col("║", "1;36"))
    print(col("╚════════════════════════════════════╝", "1;36"))
    print(col("Script Creador Por Toki | @Toki-2626 en youtube", "1;35"))
    print(col("Este script es opensource modificable siempre que dejes los créditos intactos =)", "1;33"))
    print(col("Script Gratis OpenSource", "1;32"))
    print(col("si pagaste por este script eres idiota", "1;31"))
    print()


# Script creado por Toki | @Toki-2626 en youtube
def mostrar_estado(bots):
    configured = len(bots)
    connected = sum(1 for b in bots if b.estado in (STATE_LOGIN_OK, STATE_IN_WORLD, STATE_SPAWNED))
    disconnected = sum(1 for b in bots if b.estado in (STATE_FAILED, STATE_DISCONNECTED))
    active = configured - disconnected
    print()
    print(col(traducir("status_title"), "1;36"))
    print()
    print(traducir("status_configured") + ": " + col(str(configured), "1;37"))
    print(traducir("status_active") + ": " + col(str(active), "36"))
    print(traducir("status_connected") + ": " + col(str(connected), "1;32"))
    print(traducir("status_disconnected") + ": " + col(str(disconnected), "1;31" if disconnected else "32"))
    print()
    print(traducir("state_label") + ": " + col(traducir("status_running"), "1;32"))
    print()
    print(col(traducir("status_press"), "1;33"))
    print()
    print(col("==================================", "1;36"))
    print(flush=True)


# Script creado por Toki | @Toki-2626 en youtube
def pedir_modo(default_mode):
    print(col(traducir("mode_title"), "1;36"))
    print("1. " + traducir("mode_normal"))
    print("2. " + traducir("mode_v2"))
    print("3. " + traducir("mode_farm"))
    print("4. " + traducir("mode_pvp"))
    print("5. " + traducir("mode_money"))
    defnum = {"normal": 1, "v2": 2, "farm": 3, "pvp": 4, "money": 5}.get(default_mode, 1)
    while True:
        raw = input(_etiqueta(traducir("choose_option"), defnum)).strip() or str(defnum)
        if raw == "1":
            return "normal"
        if raw == "2":
            return "v2"
        if raw == "3":
            return "farm"
        if raw == "4":
            return "pvp"
        if raw == "5":
            return "money"
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_owner(default):
    while True:
        raw = input(_etiqueta(traducir("prompt_owner"), default or None)).strip()
        if raw == "" and default:
            return default
        if re.fullmatch(r"[A-Za-z0-9_]{1,20}", raw or ""):
            return raw
        print("  " + col(traducir("invalid_owner"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def linea_estado_pvp(bot):
    estado = traducir("pvp_active_on") if bot._pvp_activo else traducir("pvp_inactive")
    modo = traducir("pvp_mode_users") if bot._pvp_modo == "lista" else traducir("pvp_mode_approachers")
    if bot._pvp_modo == "lista" and bot._pvp_objetivos:
        objetivos = ", ".join(sorted(str(o).lower() for o in bot._pvp_objetivos))
    elif bot._pvp_activo:
        objetivos = traducir("pvp_mode_approachers")
    else:
        objetivos = traducir("pvp_no_targets")
    hp = "%.0f/%.0f" % (getattr(bot, "_hp", 20.0), getattr(bot, "_hp_max", 20.0))
    return traducir("pvp_status_line", name=bot.nombre_usuario, state=estado,
                    mode=modo, targets=objetivos, hp=hp)


# Script creado por Toki | @Toki-2626 en youtube
def menu_pvp(bots, lista_skins):
    while True:
        if bots and all(b.estado in (STATE_FAILED, STATE_DISCONNECTED) for b in bots):
            break
        print()
        print(col(traducir("pvp_title"), "1;36"))
        print("1. " + traducir("pvp_attack_approachers"))
        print("2. " + traducir("pvp_attack_users"))
        print("3. " + traducir("pvp_status"))
        print("4. " + traducir("pvp_exit"))
        try:
            choice = input(_etiqueta(traducir("choose_option"), None)).strip()
        except EOFError:
            print(col(traducir("input_closed_exit"), "1;33"))
            return
        if choice == "1":
            targets = elegir_destinatarios(bots)
            if not targets:
                continue
            if all(b._pvp_activo and b._pvp_modo == "aproximadores" for b in targets):
                for b in targets:
                    b._pvp_activo = False
                    b._pvp_objetivo_eid = None
                    b._pvp_objetivo_nombre = ""
                    b._pvp_siguiente_ataque = 0.0
                print(col(traducir("pvp_active_off"), "1;33"))
            else:
                for b in targets:
                    b._pvp_activo = True
                    b._pvp_modo = "aproximadores"
                    b._pvp_objetivos = set()
                    b._pvp_objetivo_eid = None
                    b._pvp_objetivo_nombre = ""
                    b._pvp_siguiente_ataque = 0.0
                print(col(traducir("pvp_mode_approachers") + " - " + traducir("pvp_active_on"), "1;32"))
        elif choice == "2":
            visibles = {}
            for b in bots:
                for clave, nombre in getattr(b, "_lista_jugadores", {}).items():
                    visibles.setdefault(clave, nombre)
            nombres_bots = {str(b.nombre_usuario).lower() for b in bots}
            equipo_aliados = set()
            protected_names = {}
            for b in bots:
                dueno = str(getattr(b, "pvp_owner", "") or "")
                if dueno:
                    equipo_aliados.add(dueno.lower())
                    protected_names[dueno.lower()] = dueno
                equipo_aliados.update(getattr(b, "_pvp_aliados", set()))
            excluidos = set(nombres_bots) | equipo_aliados
            candidatos = [(clave, nombre) for clave, nombre in sorted(visibles.items())
                          if clave not in excluidos and clave]
            if not candidatos:
                print(col(traducir("pvp_no_players"), "1;33"))
                continue
            for idx, (_clave, nombre) in enumerate(candidatos, 1):
                print("  %d. %s" % (idx, nombre))
            try:
                raw = input(_etiqueta(traducir("pvp_select_users"), None)).strip()
            except EOFError:
                print(col(traducir("input_closed_exit"), "1;33"))
                return
            tokens = [t for t in re.split(r"[\s,;]+", raw) if t]
            elegidos = set()
            nombres_validos = {clave for clave, _nombre in candidatos}
            por_numero = {str(i): clave for i, (clave, _nombre) in enumerate(candidatos, 1)}
            for tok in tokens:
                clave_t = tok.lower()
                if clave_t in protected_names:
                    print(col(traducir("pvp_owner_protected", name=protected_names[clave_t]), "1;33"))
                    continue
                if tok in por_numero:
                    elegidos.add(por_numero[tok])
                    continue
                if clave_t in nombres_validos:
                    elegidos.add(clave_t)
                    continue
                if clave_t in nombres_bots or clave_t in equipo_aliados:
                    continue
                print(col(traducir("invalid_option"), "1;31"))
            if not elegidos:
                print(col(traducir("pvp_no_targets"), "1;33"))
                continue
            print(col(traducir("pvp_users_selected", users=", ".join(sorted(elegidos))), "1;32"))
            targets = elegir_destinatarios(bots)
            if not targets:
                continue
            for b in targets:
                b._pvp_modo = "lista"
                b._pvp_objetivos = set(elegidos)
                b._pvp_activo = True
                b._pvp_objetivo_eid = None
                b._pvp_objetivo_nombre = ""
                b._pvp_siguiente_ataque = 0.0
            print(col(traducir("pvp_mode_users") + " - " + traducir("pvp_active_on"), "1;32"))
        elif choice == "3":
            print(col(traducir("pvp_status"), "1;36"))
            for b in bots:
                print("  " + linea_estado_pvp(b))
        elif choice == "4":
            return
        else:
            print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def avisar_demasiados(count):
    print()
    print(col(traducir("v2_warn_title"), "1;33"))
    print(col(traducir("v2_warn_body"), "1;33"))
    print(col(traducir("v2_warn_question"), "1;33"))
    print("1. " + traducir("opt_yes") + "  2. " + traducir("opt_no"))
    while True:
        raw = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
        if raw == "1":
            return True
        if raw == "2":
            return False
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def preguntar_skin():
    print(col(traducir("skin_ask"), "1;36"))
    print("1. " + traducir("skin_opt_yes"))
    print("2. " + traducir("skin_opt_no"))
    while True:
        raw = input(_etiqueta(traducir("choose_option"), 2)).strip() or "2"
        if raw == "2":
            return ("random", None, None, None)
        if raw == "1":
            while True:
                path = os.path.expanduser(input(_etiqueta(traducir("skin_path_prompt"), None)).strip())
                if not os.path.isfile(path):
                    print(col(traducir("skin_not_found", path=path), "1;31"))
                    continue
                try:
                    data = leer_skin_png(path)
                except Exception as exc:
                    print(col(traducir("skin_invalid", err=exc), "1;31"))
                    continue
                return ("route", data, "Personalizada " + os.path.basename(path), path)
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def _pedir_destino():
    while True:
        raw = input(col(traducir("move_goto_prompt"), "36") + ": ").strip()
        partes = [trozo.strip() for trozo in raw.replace(";", ",").split(",")]
        try:
            if len(partes) == 2:
                return ((float(partes[0]), None, float(partes[1])), "")
            if len(partes) == 3:
                return ((float(partes[0]), float(partes[1]), float(partes[2])), "")
        except ValueError:
            pass
        if re.fullmatch(r"[A-Za-z0-9_]{3,16}", raw):
            return (None, raw)
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def preguntar_movimiento():
    print(col(traducir("move_ask"), "1;36"))
    print("1. " + traducir("move_opt_wander"))
    print("2. " + traducir("move_opt_near"))
    print("3. " + traducir("move_opt_still"))
    print("4. " + traducir("move_opt_goto"))
    print("5. " + traducir("move_opt_paused"))
    modes = {"1": "wander", "2": "near", "3": "still", "5": "paused"}
    while True:
        raw = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
        if raw == "4":
            destino, jugador = _pedir_destino()
            return ("goto", destino, jugador)
        if raw in modes:
            return (modes[raw], None, "")
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def bots_conectados(bots):
    return [b for b in bots if b.estado not in (STATE_FAILED, STATE_DISCONNECTED)]


# Script creado por Toki | @Toki-2626 en youtube
def elegir_bot(bots):
    for i, b in enumerate(bots, 1):
        print("  %d. %s [%s]" % (i, b.nombre_usuario, _texto_estado(b.estado)))
    raw = input(_etiqueta(traducir("bot_select_prompt"), None)).strip()
    try:
        idx = int(raw)
    except Exception:
        idx = -1
    if 1 <= idx <= len(bots):
        return bots[idx - 1]
    print(col(traducir("bot_invalid"), "1;31"))
    return None


# Script creado por Toki | @Toki-2626 en youtube
def elegir_destinatarios(bots):
    print(col(traducir("target_ask"), "1;36"))
    print("1. " + traducir("target_individual"))
    print("2. " + traducir("target_all"))
    while True:
        raw = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
        if raw == "1":
            bot = elegir_bot(bots)
            return [bot] if bot is not None else []
        if raw == "2":
            targets = bots_conectados(bots)
            if not targets:
                print(col(traducir("no_bots_connected"), "1;33"))
            return targets
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def pedir_texto(key):
    while True:
        raw = input(col(traducir(key), "36") + ": ").strip()
        if raw:
            return raw
        print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def detalle_bot(b):
    pos = "(%d, %d, %d)" % (int(b.posicion[0]), int(b.posicion[1]), int(b.posicion[2])) if b.posicion else "—"
    return "Bot %d %s: %s=%s | %s=%s (%s) | %s=%s | %s=%s" % (
        b.index, b.nombre_usuario, traducir("state_label"), _texto_estado(b.estado),
        traducir("skin_label"), b.nombre_skin, b.fuente_skin,
        traducir("movement_label"), traducir("move_mode_" + b.modo_movimiento),
        traducir("position_label"), pos)


# Script creado por Toki | @Toki-2626 en youtube
def aplicar_skin_aleatoria(bot, lista_skins):
    data, name, source = random.choice(lista_skins)
    bot.pedir_cambio_skin(data, name, source)
    print(col(traducir("skin_changed", name=bot.nombre_usuario, skin=name), "1;32"))


# Script creado por Toki | @Toki-2626 en youtube
def preguntar_ruta_skin():
    while True:
        path = os.path.expanduser(input(_etiqueta(traducir("skin_path_prompt"), None)).strip())
        if not os.path.isfile(path):
            print(col(traducir("skin_not_found", path=path), "1;31"))
            continue
        try:
            return leer_skin_png(path), "Personalizada " + os.path.basename(path), path
        except Exception as exc:
            print(col(traducir("skin_invalid", err=exc), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def menu_admin_v2(bots, lista_skins, reconectar=None):
    global _ADMIN_QUIET_ACTIVE
    _ADMIN_QUIET_ACTIVE = True
    try:
        return _menu_admin_v2_interno(bots, lista_skins, reconectar)
    except EOFError:
        print(col(traducir("input_closed_exit"), "1;33"))
        return None
    finally:
        _ADMIN_QUIET_ACTIVE = False


# Script creado por Toki | @Toki-2626 en youtube
def _menu_admin_v2_interno(bots, lista_skins, reconectar=None):
    while True:
        if bots and all(b.estado in (STATE_FAILED, STATE_DISCONNECTED) for b in bots):
            break
        print()
        print(col(traducir("admin_title"), "1;36"))
        print("1. " + traducir("admin_speak"))
        print("2. " + traducir("admin_commands"))
        print("3. " + traducir("admin_move"))
        print("4. " + traducir("admin_skins"))
        print("5. " + traducir("admin_manage"))
        print("6. " + traducir("admin_status"))
        print("7. " + traducir("admin_watch"))
        print("8. " + traducir("admin_farm"))
        print("9. " + traducir("admin_exit"))
        try:
            choice = input(_etiqueta(traducir("choose_option"), None)).strip()
        except EOFError:
            print(col(traducir("input_closed_exit"), "1;33"))
            return
        if choice == "1":
            targets = elegir_destinatarios(bots)
            if targets:
                text = pedir_texto("text_prompt")
                for i, b in enumerate(targets):
                    resultado = b.enviar_texto_panel(text)
                    if resultado == "sent":
                        print(col(traducir("msg_sent_from", name=b.nombre_usuario), "32"))
                    elif resultado == "queued":
                        print(col(traducir("msg_queued_from", name=b.nombre_usuario), "1;33"))
                    else:
                        print(col(traducir("bot_not_connected", name=b.nombre_usuario), "1;31"))
                    if i < len(targets) - 1:
                        time.sleep(0.55)
        elif choice == "2":
            targets = elegir_destinatarios(bots)
            if targets:
                cmd = pedir_texto("command_prompt")
                if not cmd.startswith("/"):
                    cmd = "/" + cmd
                for i, b in enumerate(targets):
                    resultado = b.enviar_texto_panel(cmd)
                    if resultado == "sent":
                        print(col(traducir("cmd_sent_from", name=b.nombre_usuario, cmd=cmd), "32"))
                    elif resultado == "queued":
                        print(col(traducir("cmd_queued_from", name=b.nombre_usuario, cmd=cmd), "1;33"))
                    else:
                        print(col(traducir("bot_not_connected", name=b.nombre_usuario), "1;31"))
                    if i < len(targets) - 1:
                        time.sleep(0.55)
        elif choice == "3":
            targets = elegir_destinatarios(bots)
            if targets:
                print("1. " + traducir("move_opt_wander"))
                print("2. " + traducir("move_opt_near"))
                print("3. " + traducir("move_opt_still"))
                print("4. " + traducir("move_opt_goto"))
                print("5. " + traducir("move_opt_paused"))
                print("6. " + traducir("admin_back"))
                modes = {"1": "wander", "2": "near", "3": "still"}
                while True:
                    sub = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
                    if sub == "6":
                        break
                    if sub in modes:
                        for b in targets:
                            b.modo_movimiento = modes[sub]
                            b.movimiento_activo = modes[sub] != "still"
                            b._objetivo = None
                            b._ruta = []
                            b._loco_estado = "quieto"
                            b._espera_hasta = 0.0
                            print(col("%s: %s" % (b.nombre_usuario, traducir("move_mode_" + modes[sub])), "32"))
                        break
                    if sub == "4":
                        destino, jugador = _pedir_destino()
                        for b in targets:
                            b.modo_movimiento = "goto"
                            b.movimiento_activo = True
                            b._destino_fijo = destino
                            b._destino_jugador = jugador
                            b._goto_anotado = False
                            b._ruta = []
                            b._objetivo = None
                            print(col("%s: %s" % (b.nombre_usuario, traducir("move_mode_goto")), "32"))
                        break
                    if sub == "5":
                        for b in targets:
                            if b.modo_movimiento == "paused":
                                previo = b._modo_previo if b._modo_previo in ("wander", "near", "still", "goto") else "wander"
                                b.modo_movimiento = previo
                            else:
                                b._modo_previo = b.modo_movimiento
                                b.modo_movimiento = "paused"
                            b.movimiento_activo = b.modo_movimiento != "still"
                            b._ruta = []
                            b._objetivo = None
                            print(col("%s: %s" % (b.nombre_usuario, traducir("move_mode_" + b.modo_movimiento)), "32"))
                        break
                    print(col(traducir("invalid_option"), "1;31"))
        elif choice == "4":
            targets = elegir_destinatarios(bots)
            if targets:
                print("1. " + traducir("skin_menu_consult"))
                print("2. " + traducir("skin_menu_random"))
                print("3. " + traducir("skin_menu_route"))
                print("4. " + traducir("admin_back"))
                while True:
                    sub = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
                    if sub == "4":
                        break
                    if sub == "1":
                        for b in targets:
                            print(col(traducir("skin_current", name=b.nombre_usuario, skin=b.nombre_skin, source=b.fuente_skin), "36"))
                        break
                    if sub == "2":
                        for i, b in enumerate(targets):
                            aplicar_skin_aleatoria(b, lista_skins)
                            if i < len(targets) - 1:
                                time.sleep(0.5)
                        break
                    if sub == "3":
                        data, sname, spath = preguntar_ruta_skin()
                        for i, b in enumerate(targets):
                            b.pedir_cambio_skin(data, sname, spath)
                            print(col(traducir("skin_changed", name=b.nombre_usuario, skin=sname), "1;32"))
                            if i < len(targets) - 1:
                                time.sleep(0.5)
                        break
                    print(col(traducir("invalid_option"), "1;31"))
        elif choice == "5":
            bot = elegir_bot(bots)
            if bot is not None:
                while True:
                    print(col("Bot %d %s" % (bot.index, bot.nombre_usuario), "1;36"))
                    print("1. " + traducir("manage_view"))
                    print("2. " + traducir("manage_reconnect"))
                    print("3. " + traducir("manage_change_skin"))
                    print("4. " + traducir("manage_disconnect"))
                    print("5. " + traducir("admin_back"))
                    sub = input(_etiqueta(traducir("choose_option"), 1)).strip() or "1"
                    if sub == "5":
                        break
                    if sub == "1":
                        print(col(detalle_bot(bot), "36"))
                    elif sub == "2":
                        ok_rec = (reconectar(bot) if reconectar is not None
                                  else (bot._evento_reinicio.set() or True))
                        if ok_rec:
                            print(col(traducir("bot_reconnected", name=bot.nombre_usuario), "1;32"))
                        else:
                            print(col(traducir("bot_not_connected", name=bot.nombre_usuario), "1;31"))
                    elif sub == "3":
                        aplicar_skin_aleatoria(bot, lista_skins)
                    elif sub == "4":
                        bot.pedir_salida()
                        print(col(traducir("bot_disconnected_ok", name=bot.nombre_usuario), "1;33"))
                        break
                    else:
                        print(col(traducir("invalid_option"), "1;31"))
        elif choice == "6":
            mostrar_estado(bots)
            for b in bots:
                print("  " + detalle_bot(b))
                if os.environ.get("MCBOT_DEBUG") and b.posicion is not None:
                    px_d, py_d, pz_d = b.posicion
                    cx_d, cz_d = int(math.floor(px_d)), int(math.floor(pz_d))
                    cy_d = int(math.floor(py_d))
                    print("    DEBUG loco=%s vel=%.2f saltos=%d primer=%s salto_ped=%s salto_en=%.2f vel_max=%.2f pos=(%.2f,%.2f,%.2f) yaw=%.1f camino=%d meta=%s intentos=%s" % (
                        getattr(b, "_loco_estado", "?"), getattr(b, "_velocidad", 0.0),
                        getattr(b, "_saltos", 0), getattr(b, "_primer_paso", None),
                        getattr(b, "_salto_pedido", None), getattr(b, "_salto_en", 0.0),
                        getattr(b, "_vel_maxima", 0.0), px_d, py_d, pz_d, getattr(b, "yaw", 0.0),
                        len(getattr(b, "_camino", []) or []), getattr(b, "_camino_meta", None),
                        getattr(b, "_metricas", None)))
                    print("    DEBUG celda=(%d,%d,%d) piso=%s libre=%s piso_arriba=%s bloques_pies=%s bloques_cab=%s" % (
                        cx_d, cy_d, cz_d, b._piso_en(px_d, pz_d), b._celda_libre(cx_d, cz_d, py_d),
                        b._piso_en(px_d + 1.0, pz_d), [p for p in ((cx_d, cy_d, cz_d), (cx_d, cy_d - 1, cz_d)) if p in b._troncos or p in b._hojas or p in b._piedras or p in b._otros_solidos or p in b._tierras],
                        [p for p in ((cx_d, cy_d + 1, cz_d), (cx_d + 1, cy_d, cz_d), (cx_d, cy_d, cz_d + 1), (cx_d - 1, cy_d, cz_d), (cx_d, cy_d, cz_d - 1)) if p in b._troncos or p in b._hojas or p in b._piedras or p in b._otros_solidos or p in b._tierras]))
                    if getattr(b, "_camino", None):
                        print("    DEBUG camino_ini=%s" % (b._camino[:3],))
                if getattr(b, "_mensajes_recientes", None):
                    print(col("  " + traducir("recent_messages") + ":", "2"))
                    for reciente in b._mensajes_recientes:
                        print("    " + str(reciente))
        elif choice == "8":
            bot = elegir_bot(bots)
            while bot is not None:
                print(col("Bot %d %s" % (bot.index, bot.nombre_usuario), "1;36"))
                estado_f = "activo" if bot.es_farm else "inactivo"
                modo_f = getattr(bot, "_farm_modo", "automatico")
                fase_f = getattr(bot, "_farm_fase", "buscar") if bot.es_farm else "-"
                parcial_f = getattr(bot, "_farm_parcial_estado", "") or "-"
                troncos_f = bot._contar_item(BLOCK_LOG) if getattr(bot, "_inventario", None) else 0
                cobble_f = bot._contar_item(ITEM_COBBLE) if getattr(bot, "_inventario", None) else 0
                print(col(traducir("farm_status") + ": farm=%s modo=%s fase=%s parcial=%s receptor=%s troncos=%d cobble=%d" % (estado_f, modo_f, fase_f, parcial_f, bot.farm_usuario or "-", troncos_f, cobble_f), "36"))
                print("1. " + traducir("farm_activate"))
                print("2. " + traducir("farm_deactivate"))
                print("3. " + traducir("farm_auto"))
                print("4. " + traducir("farm_partial"))
                print("5. " + traducir("farm_confirm"))
                print("6. " + traducir("farm_cancel"))
                print("7. " + traducir("farm_drop"))
                print("8. " + traducir("admin_back"))
                try:
                    sub = input(_etiqueta(traducir("choose_option"), 1)).strip() or "8"
                except EOFError:
                    return
                if sub == "8":
                    break
                elif sub == "1":
                    if not bot.farm_usuario:
                        bot.farm_usuario = pedir_usuario_farm()
                    raw_cant = input(_etiqueta(traducir("prompt_farm_amount"), bot.farm_cantidad or 3)).strip()
                    if raw_cant:
                        try:
                            valor_cant = int(raw_cant)
                        except Exception:
                            valor_cant = 0
                        if valor_cant <= 0:
                            print(col(traducir("farm_invalid_amount"), "1;31"))
                            continue
                        bot.farm_cantidad = valor_cant
                    elif not bot.farm_cantidad:
                        bot.farm_cantidad = 3
                    bot.es_farm = True
                    bot._farm_fase = "buscar"
                    bot._farm_etapa = "madera"
                    bot._farm_drop_id = BLOCK_LOG
                    bot._farm_bloque = None
                    bot._farm_stand = None
                    bot._farm_pendiente = None
                    bot._farm_item_eid = None
                    bot._farm_soltando = []
                    bot._farm_drops_eids = {}
                    bot._farm_drops_aceptados = 0
                    bot._farm_drops_registrados = False
                    bot._farm_hoja_pos = None
                    bot._farm_obstruccion_fallos = 0
                    bot._farm_madera_entregada = False
                    bot._farm_recogidos = {}
                    bot._farm_parcial_confirmado = False
                    bot._farm_parcial_estado = ""
                    bot._farm_parcial_intentos = 0
                    bot._farm_desde = 0.0
                    bot._farm_prog_desde = 0.0
                    bot._registrar("Farm: activado desde Bots V2 (%s, receptor %s, cantidad %d)" % (getattr(bot, "_farm_modo", "automatico"), bot.farm_usuario, bot.farm_cantidad))
                    print(col("%s: FARM activado (%s, receptor %s, cantidad %d)" % (bot.nombre_usuario, getattr(bot, "_farm_modo", "automatico"), bot.farm_usuario, bot.farm_cantidad), "1;32"))
                elif sub == "2":
                    bot.es_farm = False
                    bot._farm_parcial_confirmado = False
                    bot._farm_parcial_estado = ""
                    try:
                        bot._detener_loco()
                    except Exception:
                        pass
                    bot._registrar("Farm: desactivado desde Bots V2")
                    print(col("%s: FARM desactivado" % bot.nombre_usuario, "1;33"))
                elif sub == "3":
                    bot._farm_modo = "automatico"
                    bot._registrar("Farm: modo AUTOMATICO desde Bots V2")
                    print(col("%s: %s" % (bot.nombre_usuario, traducir("farm_auto")), "32"))
                elif sub == "4":
                    bot._farm_modo = "parcial"
                    bot._registrar("Farm: modo AUTOMATICO PARCIAL desde Bots V2")
                    print(col("%s: %s" % (bot.nombre_usuario, traducir("farm_partial")), "32"))
                elif sub == "5":
                    bot._farm_parcial_confirmado = True
                    bot._registrar("Farm parcial: entrega confirmada desde Bots V2")
                    print(col("%s: entrega parcial confirmada" % bot.nombre_usuario, "32"))
                elif sub == "6":
                    bot._farm_parcial_confirmado = False
                    bot._farm_parcial_estado = "esperando_tpa"
                    bot._farm_parcial_intentos = 0
                    bot._farm_tpa_cuando = 0.0
                    bot._registrar("Farm parcial: solicitud cancelada desde Bots V2")
                    print(col("%s: solicitud parcial cancelada" % bot.nombre_usuario, "1;33"))
                elif sub == "7":
                    cantidad_soltar = bot._contar_item(BLOCK_LOG)
                    if cantidad_soltar <= 0:
                        print(col("%s: sin troncos para soltar" % bot.nombre_usuario, "1;33"))
                    else:
                        resp_soltar = input(col("%s: ¿Soltar toda la madera (%d troncos)? (si/no): " % (bot.nombre_usuario, cantidad_soltar), "36")).strip().lower()
                        if resp_soltar in ("si", "sí", "s", "yes", "1"):
                            bot._farm_modo = getattr(bot, "_farm_modo", "automatico")
                            bot._farm_parcial_confirmado = True
                            bot._farm_parcial_estado = "entregando"
                            bot._farm_soltando = [(BLOCK_LOG, 0, cantidad_soltar)]
                            bot._farm_drops_eids = {}
                            bot._farm_drops_aceptados = 0
                            bot._farm_drops_registrados = False
                            bot._farm_drops_total = cantidad_soltar
                            bot._farm_dejar_pos = bot.posicion
                            bot._farm_desde = 0.0
                            bot._farm_fase = "entregar"
                            bot._registrar("Farm: soltando toda la madera (%d) desde Bots V2" % cantidad_soltar)
                            print(col("%s: soltando toda la madera (%d troncos)" % (bot.nombre_usuario, cantidad_soltar), "1;32"))
                        else:
                            print(col("%s: soltado cancelado" % bot.nombre_usuario, "1;33"))
                else:
                    print(col(traducir("invalid_option"), "1;31"))
        elif choice == "7":
            print(col(traducir("watch_hint"), "2"))
            while True:
                if all(b.estado in (STATE_FAILED, STATE_DISCONNECTED) for b in bots):
                    break
                mostrar_estado(bots)
                try:
                    r, _w, _x = select.select([sys.stdin], [], [], 5)
                except Exception:
                    time.sleep(5)
                    continue
                if r:
                    try:
                        line = sys.stdin.readline()
                    except Exception:
                        return
                    if line == "":
                        return
                    break
        elif choice == "9":
            return
        else:
            print(col(traducir("invalid_option"), "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def seccion_menu(titulo, paso, total):
    texto = "  ┌─ " + traducir("step_of", n=paso, t=total) + " · " + titulo + " "
    print()
    print(col(texto, "1;36") + col("─" * max(6, 52 - len(texto)), "2"))


# Script creado por Toki | @Toki-2626 en youtube
def mostrar_resumen(filas):
    def visible(s):
        return len(re.sub(r"\033\[[0-9;]*m", "", s))
    titulo = traducir("sum_title")
    ancho_etiqueta = max([len(e) for e, _v in filas] + [0])
    contenido = []
    for etiqueta, valor in filas:
        contenido.append("  " + col(etiqueta.ljust(ancho_etiqueta), "36") + " : " + valor)
    ancho = max([visible(titulo)] + [visible(c) for c in contenido]) + 4
    print()
    print(col("╔" + "═" * ancho + "╗", "1;36"))
    print(col("║", "1;36") + col(titulo.center(ancho), "1;35") + col("║", "1;36"))
    print(col("╠" + "═" * ancho + "╣", "1;36"))
    for c in contenido:
        print(col("║", "1;36") + c + " " * (ancho - visible(c)) + col("║", "1;36"))
    print(col("╚" + "═" * ancho + "╝", "1;36"))
    print()


# Script creado por Toki | @Toki-2626 en youtube
def iniciar():
    try:
        signal.signal(signal.SIGINT, signal.default_int_handler)
    except Exception:
        pass
    remembered = cargar_recordado()

    limpiar_pantalla()
    idioma = elegir_idioma(remembered.get("lang"))
    if remembered.get("lang") != idioma:
        remembered["lang"] = idioma
        guardar_recordado(remembered)
    mostrar_banner()
    modo = pedir_modo(remembered.get("mode"))
    print(col(traducir("intro_config"), "2"))
    print(col(traducir("empty_hint"), "2"))
    es_money = modo == "money"
    money_comando = remembered.get("money_command", "") or ""
    money_usuario = remembered.get("money_user", "") or ""
    try:
        money_cantidad = int(remembered.get("money_amount", 0) or 0)
    except Exception:
        money_cantidad = 0
    total_pasos = 3 if es_money else (4 if modo in ("v2", "farm", "pvp") else 3)
    if es_money:
        seccion_menu(traducir("mode_money"), 1, total_pasos)
        money_comando = pedir_comando_pago(money_comando)
        money_usuario = pedir_usuario_pago(money_usuario)
        money_cantidad = pedir_cantidad_pago(money_cantidad)
        seccion_menu(traducir("sum_server"), 2, total_pasos)
    else:
        seccion_menu(traducir("sum_server"), 1, total_pasos)
    server_display, server_ip = pedir_ip(remembered.get("ip"))
    port = pedir_puerto(remembered.get("port"))
    seccion_menu(traducir("sum_bots"), 3 if es_money else 2, total_pasos)
    count = pedir_cantidad(remembered.get("count"),
                           "prompt_money_count" if es_money else "prompt_count")
    if modo == "v2" and count > 10:
        if not avisar_demasiados(count):
            modo = "normal"
            print(col(traducir("mode_chosen_normal"), "1;32"))
    base_bots = pedir_nombre(remembered.get("bot_name"))
    message = remembered.get("message")
    veces = remembered.get("veces")
    delay = remembered.get("delay")
    if not es_money:
        seccion_menu(traducir("sum_messages"), 3, total_pasos)
        message = pedir_mensaje(remembered.get("message"))
        if message is not None:
            veces = pedir_veces(veces)
            delay = pedir_delay(delay) if veces != 0 else delay
    eleccion_skin = ("random", None, None, None)
    movimiento = "still"
    destino_ini = None
    jugador_ini = ""
    lista_skins = []
    farm_usuario = ""
    farm_material = ""
    farm_cantidad = 0
    pvp_owner = remembered.get("owner", "") or ""
    if modo in ("v2", "farm", "pvp"):
        titulo_modo = (traducir("mode_farm") if modo == "farm"
                       else traducir("mode_v2") if modo == "v2" else traducir("mode_pvp"))
        seccion_menu(titulo_modo, 4, total_pasos)
        eleccion_skin = preguntar_skin()
        if modo == "v2":
            movimiento, destino_ini, jugador_ini = preguntar_movimiento()
        if modo == "pvp":
            pvp_owner = pedir_owner(remembered.get("owner", ""))
        lista_skins = armar_skins()
    if modo == "farm":
        farm_usuario = pedir_usuario_farm()
        farm_material = pedir_material_farm()
        farm_cantidad = pedir_cantidad_farm()

    nombre_mostrado = (base_bots if base_bots.casefold() == "random"
                       else base_bots + col("####", "2"))
    if es_money:
        filas = [
            (traducir("sum_mode"), col(traducir("mode_money"), "1;35")),
            (traducir("sum_server"), server_display),
            (traducir("sum_port"), str(port)),
            (traducir("sum_bots"), str(count)),
            (traducir("sum_bot_name"), nombre_mostrado),
            (traducir("sum_money_command"), "/" + money_comando),
            (traducir("sum_money_user"), money_usuario),
            (traducir("sum_money_amount"), str(money_cantidad)),
        ]
    else:
        filas = [
            (traducir("sum_mode"), col(traducir("mode_farm") if modo == "farm" else traducir("mode_v2") if modo == "v2" else traducir("mode_pvp") if modo == "pvp" else traducir("mode_normal"), "1;35")),
            (traducir("sum_server"), server_display),
            (traducir("sum_port"), str(port)),
            (traducir("sum_bots"), str(count)),
            (traducir("sum_bot_name"), nombre_mostrado),
            (traducir("sum_messages"), traducir("sum_no_messages") if message is None else repr(message)),
        ]
        if message is None:
            filas.append((traducir("sum_times"), col(traducir("sum_no_messages_suffix"), "2")))
            filas.append((traducir("sum_delay"), col("—", "2")))
        else:
            filas.append((traducir("sum_times"), col(traducir("sum_times_infinite"), "1;35") if veces is None else str(veces)))
            filas.append((traducir("sum_delay"), col("%s s" % formatear_delay(delay), "1;33")))
        if modo in ("v2", "farm", "pvp"):
            if eleccion_skin[0] == "route":
                filas.append((traducir("sum_skin"), col(traducir("sum_skin_route", path=eleccion_skin[3]), "1;33")))
            else:
                filas.append((traducir("sum_skin"), traducir("sum_skin_random")))
            if modo == "v2":
                filas.append((traducir("sum_movement"), traducir("move_mode_" + movimiento)))
            elif modo == "pvp":
                filas.append((traducir("sum_owner"), pvp_owner))
            else:
                filas.append((traducir("prompt_farm_user"), farm_usuario))
                filas.append((traducir("prompt_farm_material"), farm_material))
                filas.append((traducir("prompt_farm_amount"), str(farm_cantidad)))
    mostrar_resumen(filas)
    guardar_recordado({"ip": server_display, "port": port, "count": count,
                     "message": message, "veces": veces, "delay": delay,
                     "bot_name": base_bots, "mode": modo, "owner": pvp_owner,
                     "lang": idioma, "money_command": money_comando,
                     "money_user": money_usuario, "money_amount": money_cantidad})
    print(traducir("starting"))
    print(flush=True)

    evento_parada = threading.Event()
    bots = []
    threads = []
    clave_servidor = "%s:%d" % (server_ip, port)
    known = cargar_conocidos()
    conocidos_servidor = known.setdefault(clave_servidor, {})
    candado_conocidos = threading.Lock()

    # Script creado por Toki | @Toki-2626 en youtube
    def anotar_entrada(bot_name):
        with candado_conocidos:
            entry = conocidos_servidor.setdefault(bot_name, {})
            try:
                entry["spawns"] = int(entry.get("spawns", 0)) + 1
            except Exception:
                entry["spawns"] = 1
            now = time.strftime("%Y-%m-%d %H:%M:%S")
            entry.setdefault("first", now)
            entry["last"] = now
            guardar_conocidos(known)

    nombres_bots = generar_nombres(base_bots, count)
    comando_pago = (construir_comando_pago(money_comando, money_usuario, money_cantidad)
                    if es_money else "")
    for i, username in enumerate(nombres_bots, 1):
        comando_auth = elegir_auth(username, conocidos_servidor)
        if modo in ("v2", "farm", "pvp"):
            if eleccion_skin[0] == "route":
                sk_bytes, sk_name, sk_src = eleccion_skin[1], eleccion_skin[2], eleccion_skin[3]
            else:
                sk_bytes, sk_name, sk_src = random.choice(lista_skins)
            sk_move = movimiento if modo == "v2" else "still"
        else:
            sk_bytes, sk_name = crear_skin("steve")
            sk_src, sk_move = "predeterminada", "still"
        bot = Bot(i, username, server_ip, port, server_display,
                  evento_parada, (None if es_money else message), SPAWN_TIMEOUT,
                  veces=veces, delay=(delay or 0.0),
                  comando_auth=comando_auth,
                  al_entrar=(lambda n=username: anotar_entrada(n)),
                  bytes_skin=sk_bytes, nombre_skin=sk_name, fuente_skin=sk_src,
                  modo_movimiento=sk_move,
                  es_farm=(modo == "farm"), farm_usuario=farm_usuario,
                  farm_cantidad=farm_cantidad,
                  destino_fijo=(destino_ini if modo == "v2" else None),
                  destino_jugador=(jugador_ini if modo == "v2" else ""),
                  modo_normal=(modo in ("normal", "money")),
                  modo_pvp=(modo == "pvp"),
                  pvp_owner=(pvp_owner if modo == "pvp" else ""),
                  pvp_aliados={n.lower() for n in nombres_bots},
                  modo_money=es_money, comando_pago=comando_pago)
        bots.append(bot)
        th = threading.Thread(target=bot.ejecutar, name="bot-%d" % i, daemon=False)
        threads.append(th)
        th.start()
        if modo in ("normal", "money"):
            time.sleep(0.35 + random.uniform(0.0, 0.25))
        else:
            time.sleep(0.15)

    def reconectar_bot(bot):
        if evento_parada.is_set():
            return False
        try:
            pos = bots.index(bot)
        except ValueError:
            return False
        bot._evento_salida.clear()
        hilo = threads[pos] if pos < len(threads) else None
        if hilo is not None and hilo.is_alive():
            bot._evento_reinicio.set()
            return True
        bot._evento_reinicio.clear()
        bot.motivo_fallo = ""
        bot.estado = STATE_NEW
        nuevo = threading.Thread(target=bot.ejecutar, name="bot-%d" % bot.index, daemon=False)
        if pos < len(threads):
            threads[pos] = nuevo
        else:
            threads.append(nuevo)
        nuevo.start()
        return True

    interrupted = False
    try:
        if modo == "v2":
            menu_admin_v2(bots, lista_skins, reconectar_bot)
        elif modo == "pvp":
            menu_pvp(bots, lista_skins)
        else:
            while any(thr.is_alive() for thr in threads):
                mostrar_estado(bots)
                for thr in threads:
                    thr.join(timeout=5.0)
                    if not thr.is_alive():
                        break
    except KeyboardInterrupt:
        interrupted = True
        print()
        print(col(traducir("ctrlc_received"), "1;33"))
    finally:
        evento_parada.set()
        for thr in threads:
            thr.join(timeout=6.0)

    print()
    print(col(traducir("final_title"), "1;36"))
    print()
    print(traducir("status_configured") + ": %d" % len(bots))
    print(traducir("status_connected") + ": %d" % sum(1 for b in bots if b.estado in
                                        (STATE_LOGIN_OK, STATE_IN_WORLD, STATE_SPAWNED)))
    print(traducir("status_disconnected") + ": %d" % sum(1 for b in bots if b.estado in
                                           (STATE_FAILED, STATE_DISCONNECTED)))
    print()
    for b in bots:
        detail = b.motivo_fallo if b.estado == STATE_FAILED else ""
        print("  Bot %d %-12s %s %s" % (b.index, b.nombre_usuario, _texto_estado(b.estado), detail))
    print()
    print("==========================================")
    print(traducir("stopped_ctrlc") if interrupted else traducir("stopped_all"))
    return 0


if __name__ == "__main__":
    sys.exit(iniciar())
