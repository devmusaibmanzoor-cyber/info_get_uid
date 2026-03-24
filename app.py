import requests
import json
import base64
from Crypto.Cipher import AES
from google.protobuf import json_format
from proto import main_pb2

# === SETTINGS ===
MAIN_KEY = base64.b64decode('WWcmdGMlREV1aDYlWmNeOA==')
MAIN_IV = base64.b64decode('Nm95WkRyMjJFM3ljaGpNJQ==')

url = "https://clientbp.ggpolarbear.com/GetPlayerPersonalShow"

token = "eyJhbGciOiJIUzI1NiIsInN2ciI6IjEiLCJ0eXAiOiJKV1QifQ.eyJhY2NvdW50X2lkIjoxNDUxMzY3NTg0MCwibmlja25hbWUiOiJHUklaTFlSTk9ZVEEiLCJub3RpX3JlZ2lvbiI6IlNHIiwibG9ja19yZWdpb24iOiJQSyIsImV4dGVybmFsX2lkIjoiNTA1NTI2MzlkZGEzZjRkNjExYWZmZGVhNTk1ZDU2MTAiLCJleHRlcm5hbF90eXBlIjo0LCJwbGF0X2lkIjoxLCJjbGllbnRfdmVyc2lvbiI6IjEuMTExLjEiLCJlbXVsYXRvcl9zY29yZSI6MTAwLCJpc19lbXVsYXRvciI6dHJ1ZSwiY291bnRyeV9jb2RlIjoiVVMiLCJleHRlcm5hbF91aWQiOjQ0MjgzMDYzOTUsInJlZ19hdmF0YXIiOjEwMjAwMDAwNywic291cmNlIjowLCJsb2NrX3JlZ2lvbl90aW1lIjoxNzY5MTU1MzIxLCJjbGllbnRfdHlwZSI6Miwic2lnbmF0dXJlX21kNSI6IiIsInVzaW5nX3ZlcnNpb24iOjAsInJlbGVhc2VfY2hhbm5lbCI6IiIsInJlbGVhc2VfdmVyc2lvbiI6Ik9CNTIiLCJleHAiOjE3NzMzNTI2MTZ9.1rjs4i8yPyslL9KiLleFhlW_CHacpdrLh0J8j9Xr0wE"

# === AES PADDING ===
def pad(data):
    pad_len = AES.block_size - (len(data) % AES.block_size)
    return data + bytes([pad_len] * pad_len)

def encrypt(data):
    cipher = AES.new(MAIN_KEY, AES.MODE_CBC, MAIN_IV)
    return cipher.encrypt(pad(data))

# === CREATE PAYLOAD ===
uid = "5780114069"

msg = main_pb2.GetPlayerPersonalShow()
json_format.ParseDict({"a": uid, "b": "7"}, msg)

proto_bytes = msg.SerializeToString()
payload = encrypt(proto_bytes)

# === HEADERS ===
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/octet-stream",
    "X-Unity-Version": "2018.4.11f1",
    "ReleaseVersion": "OB52",
    "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 11)"
}

# === REQUEST ===
response = requests.post(url, headers=headers, data=payload)

print(response.status_code)
print(response.content)