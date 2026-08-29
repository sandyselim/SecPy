# SecPy

SecPy is a Python-based defensive cybersecurity
analysis toolkit designed for learning security
automation, networking, file analysis, and log analysis.

## Features

- Network information
- DNS resolution
- HTTP security header analysis
- SHA-256 file hashing
- File integrity monitoring
- IOC extraction
- Security log analysis
- System information
- Report generation

## Technologies

-Python

-Networking

-Regular Expressions

-Cryptographic Hashing

-File Processing

-CLI

-Unit Testing

## Installation

git clone https://github.com/sandyselim/SecPy.git

cd SecPy

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

## Usage

python secpy/main.py --help

## Examples

python secpy/main.py system

python secpy/main.py network

python secpy/main.py dns example.com

python secpy/main.py hash sample.txt
## Testing

pytest

## Ethical Use

SecPy is intended for cybersecurity education,
defensive analysis, and authorized security testing.

Only use the network and HTTP analysis features
against systems and services you own or have explicit
permission to analyze.

The author is not responsible for unauthorized use.
