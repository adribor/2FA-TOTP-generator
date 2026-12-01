# 2FA TOTP Generator

A lightweight, dependency-free command-line tool for generating RFC 6238–compatible time-based one-time passwords (TOTP). It is written in pure Python and keeps the secret only in memory while it is running.

## Features

- **No external dependencies:** uses only the Python standard library.
- **Stateless operation:** the secret is not saved to disk or written to a database.
- **Live countdown:** displays the current six-digit code and the remaining validity period.
- **RFC 6238 compatible:** works with services that use standard SHA-1 TOTP, including 6-digit Base32 secrets.
- **Cross-platform:** runs on Windows, macOS, and Linux from the terminal.

## Requirements

- Python 3.8 or newer

There are no third-party packages or build steps required.

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/adribor/2FA-TOTP-generator.git
cd 2FA-TOTP-generator
```

No virtual environment or package installation is necessary.

## Usage

Start the application:

```bash
python3 generator.py
```

On Windows, you may use:

```powershell
python generator.py
```

When prompted, enter a Base32-encoded secret, for example:

```text
JBSWY3DPEHPK3PXP
```

The terminal will refresh once per second and show:

- the current six-digit TOTP code;
- the seconds remaining before the code changes;
- a visual countdown bar.

Press `Ctrl+C` to stop the program. The terminal is cleared when the process exits.

## How It Works

The generator decodes the Base32 secret, calculates the 30-second Unix-time interval, and produces an HMAC-SHA1 message authentication code. It then applies dynamic truncation and returns a six-digit code according to RFC 6238.

TOTP parameters used by this program:

| Parameter | Value |
|---|---|
| Hash algorithm | SHA-1 |
| Time step | 30 seconds |
| Code length | 6 digits |
| Secret format | Base32 |

## Project Structure

```text
.
├── generator.py  # TOTP generation and terminal interface
├── README.md     # Project documentation
└── .gitignore
```

## Security

- The secret is held in memory only for the duration of the process.
- The program does not persist, transmit, or log the secret or generated codes.
- Do not share your 2FA secret or generated codes with anyone.
- Use this tool for educational and personal purposes, and keep backups of your original account recovery codes.

## Contributing

Contributions are welcome. Please open an issue to report a bug or propose an improvement before submitting a pull request.

## License

No license has been specified for this repository. All rights remain with the repository owner unless a license is added.
