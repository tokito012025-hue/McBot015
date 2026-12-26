#!/usr/bin/env python3
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube

import base64
import ipaddress
import json
import os
import random
import re
import signal
import socket
import struct
import sys
import threading
import time
import uuid
import zlib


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
PID_FULL_CHUNK_DATA = 0x34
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

print_lock = threading.Lock()


# Script creado por Toki | @Toki-2626 en youtube
def log_line(msg):
    with print_lock:
        print(msg, flush=True)


COLOR_ENABLED = "NO_COLOR" not in os.environ


# Script creado por Toki | @Toki-2626 en youtube
def col(text, code):
    if not COLOR_ENABLED:
        return text
    return "\033[%sm%s\033[0m" % (code, text)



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
def encode_address(ip_str, port):
    out = bytearray(b"\x04")
    for octet in ip_str.split("."):
        out.append((~int(octet)) & 0xFF)
    out += be16(port)
    return bytes(out)


# Script creado por Toki | @Toki-2626 en youtube
def decode_address(data, off):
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
def pm_string(data, off):
    ln = read_be16(data, off)
    off += 2
    return data[off:off + ln], off + ln


# Script creado por Toki | @Toki-2626 en youtube
def pm_string_bytes(raw):
    return be16(len(raw)) + raw



# Script creado por Toki | @Toki-2626 en youtube
class Encapsulated:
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
def parse_encapsulated(data, off):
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
    return (Encapsulated(buf, rel), msg_idx, ord_idx, ord_chan,
            has_split, split_count, split_id, split_index, off + length)


# Script creado por Toki | @Toki-2626 en youtube
def ack_nack_records(seqs):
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
def parse_ack_nack(data):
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
def _jwt(payload_dict):
    header = {"alg": "ES384", "x5c": [""]}
    head = _b64url(json.dumps(header, separators=(",", ":")).encode("utf-8"))
    body = _b64url(json.dumps(payload_dict, separators=(",", ":"),
                               ensure_ascii=False).encode("utf-8"))
    sig = _b64url(b"\x01" * 96)
    return head + "." + body + "." + sig


# Script creado por Toki | @Toki-2626 en youtube
def build_login_packet(username, client_uuid, client_random_id, server_address, skin_rgba):
    chain_token = _jwt({
        "extraData": {"displayName": username, "identity": client_uuid, "XUID": ""},
        "identityPublicKey": MOJANG_PUBKEY,
    })
    chain_json = json.dumps({"chain": [chain_token]}, separators=(",", ":")).encode("utf-8")
    skin_token = _jwt({
        "ServerAddress": server_address,
        "ClientRandomId": client_random_id,
        "SkinId": "Steve",
        "SkinData": base64.b64encode(skin_rgba).decode("ascii"),
        "CapeData": "",
    })
    skin_raw = skin_token.encode("utf-8")
    inner = le32(len(chain_json)) + chain_json + le32(len(skin_raw)) + skin_raw
    compressed = zlib.compress(inner)
    return bytes((PID_LOGIN,)) + be32(MC_PROTOCOL) + be32(len(compressed)) + compressed


# Script creado por Toki | @Toki-2626 en youtube
def build_text_chat(source, message):
    return (bytes((PID_TEXT, TEXT_TYPE_CHAT))
            + pm_string_bytes(source.encode("utf-8"))
            + pm_string_bytes(message.encode("utf-8")))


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
class Bot:
    # Script creado por Toki | @Toki-2626 en youtube
    def __init__(self, index, username, server_ip, server_port, server_display,
                 stop_event, custom_message, spawn_timeout,
                 repeat_times=1, repeat_delay=0.0,
                 auth_command=REGISTER_COMMAND, on_spawn_record=None):
        self.index = index
        self.username = username
        self.server_ip = server_ip
        self.server_port = server_port
        self.server_display = server_display
        self.stop_event = stop_event
        self.custom_message = custom_message
        self.spawn_timeout = spawn_timeout
        self.repeat_times = repeat_times
        self.repeat_delay = float(repeat_delay)

        self._repeat_active = False
        self._repeat_remaining = 0
        self._repeat_next_at = 0.0
        self._messages_sent = 0
        self.auth_command = auth_command
        self.on_spawn_record = on_spawn_record
        self._auth_sent = None
        self._auth_window_until = 0.0
        self._auth_switched = False
        self._spawn_recorded = False

        self.state = STATE_NEW
        self.fail_reason = ""
        self.sock = None
        self.client_id = random.getrandbits(63)
        self.client_uuid = str(uuid.uuid4())
        self.client_random_id = random.getrandbits(63)
        self.mtu = 1400

        self.send_seq = 0
        self.next_message_index = 0
        self.next_order_index = 0
        self._next_split_id = 0
        self.recovery = {}

        self.last_seq = -1
        self.window_start = -1
        self.window_end = WINDOW_SIZE
        self.received_window = set()
        self.ack_queue = []
        self.nack_queue = []
        self.last_reliable = -1
        self.reliable_window = {}
        self.split_packets = {}
        self.inbox_internal = []

        self.login_success_at = None
        self.start_game_at = None
        self.spawned_at = None
        self.register_sent = False
        self.radius_sent = False
        self.chunks_seen = 0
        self._last_ping_at = 0.0
        self._handshake_ping = 0
        self._handshake_pong = 0

    # Script creado por Toki | @Toki-2626 en youtube
    def _log(self, msg):
        tag = col("[Bot %d %s]" % (self.index, self.username), "1;36")
        log_line("  %s %s" % (tag, msg))

    # Script creado por Toki | @Toki-2626 en youtube
    def _fail(self, reason):
        if self.state not in (STATE_FAILED, STATE_DISCONNECTED):
            self.state = STATE_FAILED
            self.fail_reason = reason
            log_line("  " + col("[Bot %d %s] FALLIDO: %s" % (self.index, self.username, reason), "1;31"))

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_raw(self, data):
        if self.sock is not None:
            self.sock.sendto(data, (self.server_ip, self.server_port))

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_frame(self, encapsulated_list):
        frame = bytearray()
        frame.append(FRAME_ID)
        frame += write_ltriad(self.send_seq)
        for enc in encapsulated_list:
            frame += enc.to_binary()
        data = bytes(frame)
        seq = self.send_seq
        self.send_seq += 1
        self.recovery[seq] = [data, time.monotonic(), 0]
        self._send_raw(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_encapsulated(self, buffer, reliability=REL_RELIABLE_ORDERED):
        max_size = self.mtu - 60
        fragments = []
        if len(buffer) > max_size:
            pieces = [buffer[i:i + max_size] for i in range(0, len(buffer), max_size)]
            split_id = self._next_split_id
            self._next_split_id = (self._next_split_id + 1) % 65536
            base_msg = self.next_message_index
            self.next_message_index += len(pieces)
            base_order = self.next_order_index
            if reliability == REL_RELIABLE_ORDERED:
                self.next_order_index += 1
                self.next_message_index = self.next_message_index
            for i, piece in enumerate(pieces):
                enc = Encapsulated(piece, reliability)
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
            enc = Encapsulated(buffer, reliability)
            if reliability != REL_UNRELIABLE:
                enc.message_index = self.next_message_index
                self.next_message_index += 1
            if reliability == REL_RELIABLE_ORDERED:
                enc.order_index = self.next_order_index
                self.next_order_index += 1
                enc.order_channel = 0
            fragments.append(enc)
        for enc in fragments:
            self._send_frame([enc])

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_mc(self, packet_bytes):
        self._send_encapsulated(b"\xfe" + packet_bytes, REL_RELIABLE_ORDERED)

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_ack_nack(self):
        if self.ack_queue:
            seqs = self.ack_queue
            self.ack_queue = []
            self._send_raw(bytes((ID_ACK,)) + ack_nack_records(seqs))
        if self.nack_queue:
            seqs = self.nack_queue
            self.nack_queue = []
            self._send_raw(bytes((ID_NACK,)) + ack_nack_records(seqs))

    # Script creado por Toki | @Toki-2626 en youtube
    def _retransmit_old(self):
        now = time.monotonic()
        dead = []
        for seq, item in list(self.recovery.items()):
            data, sent_at, retries = item
            if now - sent_at >= 3.0:
                if retries >= 8:
                    dead.append(seq)
                else:
                    item[1] = now
                    item[2] = retries + 1
                    self._send_raw(data)
        for seq in dead:
            del self.recovery[seq]
        if dead:
            self._fail("sin ACK del servidor tras reintentos (datagramas %s)" % dead[:4])

    # Script creado por Toki | @Toki-2626 en youtube
    def _recv_datagram(self):
        try:
            data, _addr = self.sock.recvfrom(65536)
            return data
        except socket.timeout:
            return None
        except OSError:
            return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _handle_datagram(self, data):
        if not data:
            return
        pid = data[0]
        if 0x80 <= pid <= 0x8F:
            if len(data) < 4:
                return
            seq = read_ltriad(data, 1)
            if seq < self.window_start or seq > self.window_end or seq in self.received_window:
                return
            diff = seq - self.last_seq
            self.ack_queue.append(seq)
            self.received_window.add(seq)
            if diff != 1:
                for missing in range(self.last_seq + 1, seq):
                    if missing not in self.received_window:
                        self.nack_queue.append(missing)
            if diff >= 1:
                self.last_seq = seq
                self.window_start += diff
                self.window_end += diff
            off = 4
            while off < len(data):
                enc, msg_idx, ord_idx, ord_chan, has_split, scount, sid, sindex, off = \
                    parse_encapsulated(data, off)
                enc.message_index = msg_idx
                enc.order_index = ord_idx
                enc.order_channel = ord_chan
                enc.has_split = has_split
                enc.split_count = scount
                enc.split_id = sid
                enc.split_index = sindex
                self._handle_encapsulated(enc)
            self.received_window = {s for s in self.received_window if s >= self.window_start}
        elif pid == ID_ACK:
            for seq in parse_ack_nack(data[1:]):
                self.recovery.pop(seq, None)
        elif pid == ID_NACK:
            for seq in parse_ack_nack(data[1:]):
                item = self.recovery.pop(seq, None)
                if item is not None:
                    self._send_raw(item[0])
                    self.recovery[seq] = [item[0], time.monotonic(), item[2] + 1]
        else:
            self._handle_unconnected(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _handle_unconnected(self, data):
        if self.state == STATE_CONNECTED or self.state in (STATE_LOGIN_SENT, STATE_LOGIN_OK,
                                                            STATE_IN_WORLD, STATE_SPAWNED):
            return
        self.inbox_internal.append(data)

    # Script creado por Toki | @Toki-2626 en youtube
    def _handle_encapsulated(self, enc):
        if enc.reliability != REL_UNRELIABLE and enc.message_index is not None:
            expected = self.last_reliable + 1
            if enc.message_index != expected:
                if self.window_start <= enc.message_index <= self.window_end + WINDOW_SIZE:
                    self.reliable_window[enc.message_index] = enc
                return
            self.last_reliable = enc.message_index
            self._route_encapsulated(enc)
            while (self.last_reliable + 1) in self.reliable_window:
                nxt = self.reliable_window.pop(self.last_reliable + 1)
                self.last_reliable = nxt.message_index
                self._route_encapsulated(nxt)
        else:
            self._route_encapsulated(enc)

    # Script creado por Toki | @Toki-2626 en youtube
    def _route_encapsulated(self, enc):
        if enc.has_split:
            if enc.split_count is None or enc.split_count >= MAX_SPLIT_SIZE \
                    or enc.split_index >= enc.split_count:
                return
            entry = self.split_packets.get(enc.split_id)
            if entry is None:
                if len(self.split_packets) >= 64:
                    return
                entry = [enc.split_count, {}]
                self.split_packets[enc.split_id] = entry
            entry[1][enc.split_index] = enc.buffer
            if len(entry[1]) == entry[0]:
                full = b"".join(entry[1][i] for i in range(entry[0]))
                del self.split_packets[enc.split_id]
                self._route_buffer(full)
            return
        self._route_buffer(enc.buffer)

    # Script creado por Toki | @Toki-2626 en youtube
    def _route_buffer(self, buffer):
        if not buffer:
            return
        first = buffer[0]
        connected = self.state in (STATE_CONNECTED, STATE_LOGIN_SENT, STATE_LOGIN_OK,
                                   STATE_IN_WORLD, STATE_SPAWNED)
        if first < 0x80:
            if first == ID_SERVER_HANDSHAKE:
                self._handshake_pong = self._parse_server_handshake(buffer)
                self.inbox_internal.append(buffer)
            elif first == ID_PING and connected:
                if len(buffer) >= 9:
                    ping_id = struct.unpack_from(">q", buffer, 1)[0]
                    self._send_encapsulated(bytes((ID_PONG,)) + belong(ping_id), REL_UNRELIABLE)
            return
        if not connected:
            self.inbox_internal.append(buffer)
            return
        self._handle_mc_buffer(buffer)

    # Script creado por Toki | @Toki-2626 en youtube
    def _parse_server_handshake(self, buffer):
        try:
            off = 1
            _ip, _port, off = decode_address(buffer, off)
            off += 2
            for _ in range(10):
                _ip, _port, off = decode_address(buffer, off)
            _send_ping = struct.unpack_from(">q", buffer, off)[0]
            off += 8
            send_pong = struct.unpack_from(">q", buffer, off)[0]
            return send_pong
        except Exception:
            return 0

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
                self._handle_mc_packet(raw[off:off + ln])
                off += ln
        else:
            self._handle_mc_packet(buffer)

    # Script creado por Toki | @Toki-2626 en youtube
    def _handle_mc_packet(self, packet):
        if not packet:
            return
        pid = packet[0]
        body = packet[1:]
        if pid == PID_PLAY_STATUS:
            if len(body) < 4:
                return
            status = struct.unpack_from(">i", body, 0)[0]
            if status == PLAY_STATUS_LOGIN_SUCCESS:
                if self.login_success_at is None:
                    self.state = STATE_LOGIN_OK
                    self.login_success_at = time.monotonic()
                    self._log("LOGIN_SUCCESS del servidor")
            elif status == PLAY_STATUS_LOGIN_FAILED_CLIENT:
                self._fail("LOGIN_FAILED_CLIENT (protocolo cliente rechazado; se envió %d)" % MC_PROTOCOL)
            elif status == PLAY_STATUS_LOGIN_FAILED_SERVER:
                self._fail("LOGIN_FAILED_SERVER (servidor obsoleto para este cliente)")
            elif status == PLAY_STATUS_PLAYER_SPAWN:
                if self.state != STATE_SPAWNED:
                    self.state = STATE_SPAWNED
                    self.spawned_at = time.monotonic()
                    self._log("PLAYER_SPAWN confirmado: bot dentro del mundo")
                    self._send_register_and_message()
            return
        if pid == PID_START_GAME:
            if self.state in (STATE_LOGIN_OK, STATE_CONNECTED, STATE_LOGIN_SENT):
                self.state = STATE_IN_WORLD
                self.start_game_at = time.monotonic()
                self._log("StartGame recibido")
                if not self.radius_sent:
                    self.radius_sent = True
                    self._send_mc(build_request_chunk_radius(5))
                    self._log("RequestChunkRadius(5) enviado")
            return
        if pid == PID_DISCONNECT:
            try:
                raw, _ = pm_string(body, 0)
                reason = raw.decode("utf-8", "replace")
            except Exception:
                reason = "(sin motivo legible)"
            self._fail("Disconnect: " + reason)
            return
        if pid == PID_TEXT:
            self._log_chat(body)
            return
        if pid == PID_FULL_CHUNK_DATA:
            self.chunks_seen += 1
            return
        if pid == PID_CHUNK_RADIUS_UPDATED:
            return

    @staticmethod
    # Script creado por Toki | @Toki-2626 en youtube
    def _auth_switch_suggestion(sent, clean_text):
        t = clean_text.casefold()
        if sent == REGISTER_COMMAND:
            if (("already" in t and ("regist" in t or "/login" in t))
                    or "ya está registrado" in t or "ya estas registrado" in t
                    or "already registered" in t or "use /login" in t or "usa /login" in t):
                return LOGIN_COMMAND
        elif sent == LOGIN_COMMAND:
            if ("not registered" in t or "isn't registered" in t or "no registrado" in t
                    or "aún no registrado" in t or "register first" in t
                    or "primero regístrate" in t or "need to register" in t):
                return REGISTER_COMMAND
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _maybe_switch_auth(self, text):
        if not self._auth_sent or self._auth_switched:
            return
        if time.monotonic() > self._auth_window_until:
            return
        clean = re.sub(r"§.", "", text)
        sugg = self._auth_switch_suggestion(self._auth_sent, clean)
        if sugg:
            self._auth_switched = True
            self._auth_sent = sugg
            self._auth_window_until = time.monotonic() + 15.0
            self._send_mc(build_text_chat(self.username, sugg))
            self._log(col("El servidor pide el otro comando de auth; enviado: " + sugg, "1;33"))

    # Script creado por Toki | @Toki-2626 en youtube
    def _log_chat(self, body):
        try:
            typ = body[0]
            off = 1
            if typ in (TEXT_TYPE_CHAT, 3):
                src, off = pm_string(body, off)
                msg, off = pm_string(body, off)
                text = msg.decode("utf-8", "replace")
                self._log("chat [%s] %s" % (src.decode("utf-8", "replace"), text))
            elif typ == 2:
                msg, off = pm_string(body, off)
                text = msg.decode("utf-8", "replace")
                self._log("server: " + text)
            else:
                msg, off = pm_string(body, off)
                text = msg.decode("utf-8", "replace")
                self._log("server: " + text)
            self._maybe_switch_auth(text)
        except Exception:
            pass

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_register_and_message(self):
        if self.register_sent:
            return
        self.register_sent = True
        self._auth_sent = self.auth_command
        self._auth_window_until = time.monotonic() + 15.0
        self._send_mc(build_text_chat(self.username, self.auth_command))
        self._log("Comando enviado: " + self.auth_command)
        if self.on_spawn_record is not None and not self._spawn_recorded:
            self._spawn_recorded = True
            try:
                self.on_spawn_record()
            except Exception:
                pass
        if self.custom_message and self.repeat_times == 0:
            self._log("Veces a decir = 0: no se envía mensaje personalizado")
        elif self.custom_message:
            self._send_custom_once()
            if self.repeat_times is None:
                self._repeat_active = True
                self._repeat_remaining = None
            elif self.repeat_times > 1:
                self._repeat_active = True
                self._repeat_remaining = self.repeat_times - 1
            else:
                self._log("Mensaje completado: 1 vez")
            self._repeat_next_at = time.monotonic() + self.repeat_delay

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_custom_once(self):
        self._send_mc(build_text_chat(self.username, self.custom_message))
        self._messages_sent += 1
        if self.repeat_times is None:
            self._log("Mensaje enviado (%d, indefinido): %r"
                      % (self._messages_sent, self.custom_message))
        else:
            self._log("Mensaje enviado (%d/%d): %r"
                      % (self._messages_sent, self.repeat_times, self.custom_message))

    # Script creado por Toki | @Toki-2626 en youtube
    def _tick_repeats(self):
        if not self._repeat_active or not self.custom_message:
            return
        now = time.monotonic()
        if now < self._repeat_next_at:
            return
        self._send_custom_once()
        self._repeat_next_at = now + self.repeat_delay
        if self._repeat_remaining is not None:
            self._repeat_remaining -= 1
            if self._repeat_remaining <= 0:
                self._repeat_active = False
                self._log("Mensajes completados: %d veces" % self._messages_sent)

    # Script creado por Toki | @Toki-2626 en youtube
    def _send_text(self, message):
        self._send_mc(build_text_chat(self.username, message))

    # Script creado por Toki | @Toki-2626 en youtube
    def _wait_unconnected(self, want_id, timeout_s):
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline and not self.stop_event.is_set():
            data = self._recv_datagram()
            if data is None:
                continue
            if data and data[0] == want_id:
                return data
            if data and 0x80 <= data[0] <= 0x8F:
                self._handle_datagram(data)
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _wait_internal(self, want_id, timeout_s):
        deadline = time.monotonic() + timeout_s
        checked = 0
        while time.monotonic() < deadline and not self.stop_event.is_set():
            while checked < len(self.inbox_internal):
                buf = self.inbox_internal[checked]
                checked += 1
                if buf and buf[0] == want_id:
                    return buf
            data = self._recv_datagram()
            if data is not None:
                self._handle_datagram(data)
            self._send_ack_nack()
        return None

    # Script creado por Toki | @Toki-2626 en youtube
    def _handshake(self):
        self.state = STATE_RAKNET
        ping_id = random.getrandbits(63)
        self._send_raw(bytes((ID_UNCONNECTED_PING,)) + belong(ping_id) + MAGIC)
        pong = self._wait_unconnected(ID_UNCONNECTED_PONG, 3.0)
        if pong is not None:
            try:
                off = 1 + 8 + 8 + 16
                name_raw, _ = pm_string(pong, off)
                self._log("Pong del servidor: " + name_raw.decode("utf-8", "replace")[:160])
            except Exception:
                self._log("Pong del servidor recibido")
        else:
            self._log("Sin respuesta a UnconnectedPing (se continúa con OpenConnection)")

        req1 = bytes((ID_OPEN_CONN_REQ1,)) + MAGIC + bytes((RAKNET_PROTOCOL,))
        req1 = req1 + b"\x00" * (1200 - len(req1))
        reply1 = None
        for _attempt in range(3):
            self._send_raw(req1)
            reply1 = self._wait_unconnected(ID_OPEN_CONN_REPLY1, 3.0)
            if reply1 is not None:
                break
        if reply1 is None:
            self._fail("sin OPEN_CONNECTION_REPLY_1 (¿IP/puerto correctos? ¿servidor escuchando UDP?)")
            return False

        req2 = (bytes((ID_OPEN_CONN_REQ2,)) + MAGIC
                + encode_address(self.server_ip, self.server_port)
                + be16(self.mtu) + belong(self.client_id))
        reply2 = None
        for _attempt in range(3):
            self._send_raw(req2)
            reply2 = self._wait_unconnected(ID_OPEN_CONN_REPLY2, 3.0)
            if reply2 is not None:
                break
        if reply2 is None:
            self._fail("sin OPEN_CONNECTION_REPLY_2")
            return False
        try:
            self.mtu = min(read_be16(reply2, 1 + 16 + 8 + 7), 1432)
        except Exception:
            pass
        self._log("RakNet abierto (MTU %d, serverID OK)" % self.mtu)

        self._handshake_ping = int(time.time() * 1000)
        connect_buf = bytes((ID_CLIENT_CONNECT,)) + belong(self.client_id) \
            + belong(self._handshake_ping) + b"\x00"
        srv_hs = None
        for _attempt in range(3):
            self._send_encapsulated(connect_buf, REL_RELIABLE_ORDERED)
            srv_hs = self._wait_internal(ID_SERVER_HANDSHAKE, 3.0)
            if srv_hs is not None:
                break
        if srv_hs is None:
            self._fail("sin SERVER_HANDSHAKE tras CLIENT_CONNECT")
            return False

        addrs = encode_address(self.server_ip, self.server_port)
        for _i in range(9):
            addrs += encode_address("0.0.0.0", 0)
        handshake_buf = (bytes((ID_CLIENT_HANDSHAKE,)) + addrs
                         + belong(self._handshake_ping) + belong(self._handshake_pong))
        self._send_encapsulated(handshake_buf, REL_RELIABLE_ORDERED)
        self.state = STATE_CONNECTED
        self._log("RakNet CONNECTED (sesión abierta en el servidor)")
        return True

    # Script creado por Toki | @Toki-2626 en youtube
    def run(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.sock.settimeout(0.2)
            self.sock.connect((self.server_ip, self.server_port))
            if not self._handshake():
                return
            if self.stop_event.is_set():
                return
            skin = bytes((200, 160, 120, 255)) * (64 * 32)
            login = build_login_packet(self.username, self.client_uuid,
                                       self.client_random_id,
                                       "%s:%d" % (self.server_ip, self.server_port), skin)
            self.state = STATE_LOGIN_SENT
            self._send_mc(login)
            self._log("LoginPacket 0.15.10 enviado (protocolo %d, %d bytes)"
                      % (MC_PROTOCOL, len(login)))
            login_deadline = time.monotonic() + 15.0
            while not self.stop_event.is_set() and self.state not in (STATE_FAILED, STATE_DISCONNECTED):
                data = self._recv_datagram()
                if data is not None:
                    self._handle_datagram(data)
                self._send_ack_nack()
                self._retransmit_old()
                self._tick_repeats()
                now = time.monotonic()
                if now - self._last_ping_at >= 4.0:
                    self._last_ping_at = now
                    self._send_encapsulated(bytes((ID_PING,)) + belong(int(now * 1000)),
                                            REL_UNRELIABLE)
                if self.state == STATE_LOGIN_SENT and now > login_deadline:
                    self._fail("sin LOGIN_SUCCESS en 15s tras enviar LoginPacket")
                    break
                if self.state in (STATE_LOGIN_OK, STATE_IN_WORLD) \
                        and self.login_success_at is not None \
                        and now - self.login_success_at > self.spawn_timeout \
                        and self.state != STATE_SPAWNED:
                    self._fail("sin PLAYER_SPAWN en %ds (¿chunks no enviados?)" % self.spawn_timeout)
                    break
        except KeyboardInterrupt:
            pass
        except Exception as exc:
            self._fail("%s: %s" % (type(exc).__name__, exc))
        finally:
            self.close_graceful()

    # Script creado por Toki | @Toki-2626 en youtube
    def close_graceful(self):
        if self.sock is None:
            if self.state != STATE_FAILED:
                self.state = STATE_DISCONNECTED
            return
        try:
            if self.state not in (STATE_FAILED, STATE_DISCONNECTED):
                try:
                    self._send_mc(bytes((PID_DISCONNECT,)) + pm_string_bytes(b""))
                except Exception:
                    pass
                try:
                    self._send_encapsulated(bytes((ID_CLIENT_DISCONNECT,)), REL_UNRELIABLE)
                except Exception:
                    pass
                time.sleep(0.15)
        finally:
            try:
                self.sock.close()
            except Exception:
                pass
            self.sock = None
            if self.state != STATE_FAILED:
                self.state = STATE_DISCONNECTED




CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcbot_config.json")
DEFAULT_CONFIG = {"ip": "127.0.0.1", "port": 19132, "count": 1, "message": None,
                  "veces": 1, "delay": 1.0, "bot_name": "Tokito"}

KNOWN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcbot_known.json")


# Script creado por Toki | @Toki-2626 en youtube
def load_known():
    try:
        with open(KNOWN_FILE, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


# Script creado por Toki | @Toki-2626 en youtube
def save_known(known):
    tmp = KNOWN_FILE + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(known, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, KNOWN_FILE)
    except Exception:
        pass


# Script creado por Toki | @Toki-2626 en youtube
def generate_bot_names(base, count, rng=None):
    rng = rng or random
    names = []
    while len(names) < count:
        cand = "%s%d" % (base, rng.randint(1000, 9999))
        if cand not in names:
            names.append(cand)
    return names


# Script creado por Toki | @Toki-2626 en youtube
def choose_auth_command(name, known_for_server):
    entry = (known_for_server or {}).get(name, {})
    try:
        spawns = int(entry.get("spawns", 0))
    except Exception:
        spawns = 0
    return LOGIN_COMMAND if spawns >= 1 else REGISTER_COMMAND
SPAWN_TIMEOUT = 90


# Script creado por Toki | @Toki-2626 en youtube
def load_remembered():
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
def save_remembered(cfg):
    tmp = CONFIG_FILE + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, CONFIG_FILE)
    except Exception:
        pass


# Script creado por Toki | @Toki-2626 en youtube
def _prompt_label(text, default_text):
    if default_text is None or default_text == "":
        return col(text, "1;36") + ": "
    return col(text, "1;36") + " [" + col(str(default_text), "1;33") + "]: "


# Script creado por Toki | @Toki-2626 en youtube
def prompt_ip(default):
    while True:
        value = input(_prompt_label("IP del servidor", default)).strip() or (default or "")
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
        print("  " + col("Valor no válido: escribe una IPv4 o un hostname resoluble.", "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def prompt_port(default):
    while True:
        raw = input(_prompt_label("Puerto", default)).strip() \
            or (str(default) if default is not None else "")
        try:
            value = int(raw)
        except Exception:
            value = -1
        if 1 <= value <= 65535:
            return value
        print("  " + col("Puerto no válido: debe estar entre 1 y 65535.", "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def prompt_count(default):
    while True:
        raw = input(_prompt_label("Cantidad", default)).strip() \
            or (str(default) if default is not None else "")
        try:
            value = int(raw)
        except Exception:
            value = -1
        if 1 <= value <= MAX_BOTS_HARD_LIMIT:
            return value
        print("  " + col("Cantidad no válida: número positivo (máximo seguro %d)."
                         % MAX_BOTS_HARD_LIMIT, "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def prompt_bot_name(default):
    while True:
        raw = input(_prompt_label("Nombre de bots", default)).strip() or (default or "")
        if re.fullmatch(r"[A-Za-z0-9_]{1,11}", raw or ""):
            return raw
        print("  " + col("Nombre no válido: usa letras, números o _ (máx. 11 caracteres; "
                         "se añade un número aleatorio de 4 dígitos).", "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def prompt_message(default):
    label_default = default if default else "No"
    while True:
        raw = input(_prompt_label("Mensajes al unirse (No/mensaje)", label_default)).strip()
        if raw == "":
            return default
        if raw.casefold() == "no":
            return None
        if len(raw) > 500:
            print("  " + col("Mensaje demasiado largo (máx. 500 caracteres).", "1;31"))
            continue
        return raw


# Script creado por Toki | @Toki-2626 en youtube
def fmt_delay(value):
    return "%g" % float(value)


# Script creado por Toki | @Toki-2626 en youtube
def prompt_times(default):
    label_default = "indefinido" if default is None else default
    while True:
        raw = input(_prompt_label("Veces a decir", label_default)).strip()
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
        print("  " + col("Veces no válido: escribe un número >= 0 (0 = no enviar) o 'indefinido'.", "1;31"))


# Script creado por Toki | @Toki-2626 en youtube
def prompt_delay(default):
    while True:
        label_default = fmt_delay(default) if default is not None else None
        raw = input(_prompt_label("Delay (segundos)", label_default)).strip()
        if raw == "" and default is not None:
            raw = str(default)
        try:
            value = float(raw)
        except Exception:
            value = -1.0
        if value < 0:
            print("  " + col("Delay no válido: escribe 0 o más segundos (p. ej. 0.5, 2, 5).", "1;31"))
            continue
        return value


# Script creado por Toki | @Toki-2626 en youtube
# Script creado por Toki | @Toki-2626 en youtube
def clear_screen():
    if sys.stdout.isatty():
        print("\033[2J\033[H", end="", flush=True)


# Script creado por Toki | @Toki-2626 en youtube
def print_banner():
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
def print_status(bots):
    configured = len(bots)
    connected = sum(1 for b in bots if b.state in (STATE_LOGIN_OK, STATE_IN_WORLD, STATE_SPAWNED))
    disconnected = sum(1 for b in bots if b.state in (STATE_FAILED, STATE_DISCONNECTED))
    active = configured - disconnected
    print()
    print(col("========== MCBOT STATUS ==========", "1;36"))
    print()
    print("Bots configurados: " + col(str(configured), "1;37"))
    print("Bots activos: " + col(str(active), "36"))
    print("Bots conectados: " + col(str(connected), "1;32"))
    print("Bots desconectados: " + col(str(disconnected), "1;31" if disconnected else "32"))
    print()
    print("Estado: " + col("EJECUTÁNDOSE", "1;32"))
    print()
    print(col("Presiona CTRL + C para detener.", "1;33"))
    print()
    print(col("==================================", "1;36"))
    print(flush=True)


# Script creado por Toki | @Toki-2626 en youtube
def main():
    try:
        signal.signal(signal.SIGINT, signal.default_int_handler)
    except Exception:
        pass
    remembered = load_remembered()

    clear_screen()
    print_banner()
    print("Introduce los datos del servidor local.")
    print("Deja un campo vacío para usar el valor recordado entre corchetes.")
    print()
    server_display, server_ip = prompt_ip(remembered.get("ip"))
    port = prompt_port(remembered.get("port"))
    count = prompt_count(remembered.get("count"))
    bot_base = prompt_bot_name(remembered.get("bot_name"))
    message = prompt_message(remembered.get("message"))
    veces = remembered.get("veces")
    delay = remembered.get("delay")
    if message is not None:
        veces = prompt_times(veces)
        delay = prompt_delay(delay) if veces != 0 else delay

    print()
    print(col("========== CONFIGURACIÓN ==========", "1;36"))
    print()
    print(col("Servidor: ", "36") + server_display)
    print(col("Puerto: ", "36") + str(port))
    print(col("Bots: ", "36") + str(count))
    print(col("Nombre de bots: ", "36") + bot_base + col("####", "2")
          + "  (aleatorio; antes entrados en este servidor: /login, nuevos: /register)")
    print(col("Mensajes: ", "36") + ("No" if message is None else repr(message)))
    if message is None:
        print(col("Veces a decir: ", "36") + col("— (sin mensajes)", "2"))
        print(col("Delay: ", "36") + col("—", "2"))
    else:
        print(col("Veces a decir: ", "36")
              + (col("indefinido (infinitamente)", "1;35") if veces is None else str(veces)))
        print(col("Delay: ", "36") + col("%s s" % fmt_delay(delay), "1;33"))
    print()
    print(col("===================================", "1;36"))
    print()
    save_remembered({"ip": server_display, "port": port, "count": count,
                     "message": message, "veces": veces, "delay": delay,
                     "bot_name": bot_base})
    print("Iniciando...")
    print(flush=True)

    stop_event = threading.Event()
    bots = []
    threads = []
    server_key = "%s:%d" % (server_ip, port)
    known = load_known()
    known_for_server = known.setdefault(server_key, {})
    known_lock = threading.Lock()

    # Script creado por Toki | @Toki-2626 en youtube
    def record_spawn(bot_name):
        with known_lock:
            entry = known_for_server.setdefault(bot_name, {})
            try:
                entry["spawns"] = int(entry.get("spawns", 0)) + 1
            except Exception:
                entry["spawns"] = 1
            now = time.strftime("%Y-%m-%d %H:%M:%S")
            entry.setdefault("first", now)
            entry["last"] = now
            save_known(known)

    bot_names = generate_bot_names(bot_base, count)
    for i, username in enumerate(bot_names, 1):
        auth_command = choose_auth_command(username, known_for_server)
        bot = Bot(i, username, server_ip, port, server_display,
                  stop_event, message, SPAWN_TIMEOUT,
                  repeat_times=veces, repeat_delay=(delay or 0.0),
                  auth_command=auth_command,
                  on_spawn_record=(lambda n=username: record_spawn(n)))
        bots.append(bot)
        th = threading.Thread(target=bot.run, name="bot-%d" % i, daemon=False)
        threads.append(th)
        th.start()
        time.sleep(0.15)

    interrupted = False
    try:
        while any(t.is_alive() for t in threads):
            print_status(bots)
            for t in threads:
                t.join(timeout=5.0)
                if not t.is_alive():
                    break
    except KeyboardInterrupt:
        interrupted = True
        print()
        print("CTRL+C recibido: deteniendo bots ordenadamente...")
    finally:
        stop_event.set()
        for t in threads:
            t.join(timeout=6.0)

    print()
    print("========== MCBOT STATUS (FINAL) ==========")
    print()
    print("Bots configurados: %d" % len(bots))
    print("Bots conectados: %d" % sum(1 for b in bots if b.state in
                                        (STATE_LOGIN_OK, STATE_IN_WORLD, STATE_SPAWNED)))
    print("Bots desconectados: %d" % sum(1 for b in bots if b.state in
                                           (STATE_FAILED, STATE_DISCONNECTED)))
    print()
    for b in bots:
        detail = b.fail_reason if b.state == STATE_FAILED else ""
        print("  Bot %d %-12s %s %s" % (b.index, b.username, b.state, detail))
    print()
    print("==========================================")
    print("Detenido con CTRL+C." if interrupted else "Todos los bots han terminado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
