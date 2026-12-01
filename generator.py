import base64
import hashlib
import hmac
import os
import struct
import time


def genera_totp(secret_base32):
  # Pulisce eventuali spazi e aggiunge il padding '=' se mancante
  secret_pulito = secret_base32.replace(" ", "").upper()
  padding = len(secret_pulito) % 8
  if padding != 0:
    secret_pulito += "=" * (8 - padding)

  key = base64.b32decode(secret_pulito, casefold=True)
  intervallo = int(time.time() // 30)
  msg = struct.pack(">Q", intervallo)
  digest = hmac.new(key, msg, hashlib.sha1).digest()
  offset = digest[-1] & 0x0F
  codice_binario = struct.unpack(">I", digest[offset : offset + 4])[0] & 0x7FFFFFFF
  codice = codice_binario % 1000000
  return f"{codice:06d}"


if __name__ == "__main__":
  secret = input("Incolla la chiave segreta 2FA: ").strip()

  # Verifica rapida che la chiave sia valida prima di avviare il timer
  try:
    genera_totp(secret)
  except Exception:
    print("❌ Chiave non valida! Assicurati che sia in formato Base32.")
    exit(1)

  try:
    while True:
      os.system("cls" if os.name == "nt" else "clear")

      secondi_rimanenti = 30 - (int(time.time()) % 30)
      barra = "█" * secondi_rimanenti + "░" * (30 - secondi_rimanenti)
      codice = genera_totp(secret)
      codice_formattato = f"{codice[:3]} {codice[3:]}"

      print("====================================")
      print(f" 🔐 CODICE 2FA:   {codice_formattato}")
      print(f" ⏳ Scade tra:    {secondi_rimanenti:2d}s")
      print(f" [{barra}]")
      print("====================================")
      print(" Premi Ctrl+C per uscire")

      time.sleep(1)
  except KeyboardInterrupt:
    os.system("cls" if os.name == "nt" else "clear")
    print("Chiuso.")
