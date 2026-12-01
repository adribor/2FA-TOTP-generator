# 🔐 CLI 2FA Authenticator (TOTP)

Un generatore di codici 2FA (Time-based One-Time Password - RFC 6238) minimale, leggero e **stateless** scritto in pure Python, senza alcuna dipendenza esterna.

## ✨ Caratteristiche
- **Zero dipendenze:** Usa solo la libreria standard di Python.
- **Stateless (Nessun salvataggio):** Le chiavi segrete vivono solo in memoria durante l'esecuzione e non vengono mai scritte su disco.
- **Timer in tempo reale:** Barra di avanzamento nel terminale con aggiornamento ogni secondo.
- **Standard RFC 6238:** Compatibile con Google Authenticator, GitHub, Discord, Amazon, ecc.

## 🚀 Utilizzo

```bash
python3 generator.py
```
Incolla la tua chiave segreta Base32 (es. `JBSWY3DPEHPK3PXP`) e premi Invio. Premi `Ctrl+C` per uscire e pulire il terminale.
