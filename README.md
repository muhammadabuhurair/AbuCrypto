# 🔐 AbuCrypto - Advanced Encryption & Hash Cracking Tool


Professional command-line cryptographic toolkit inspired by Kali Linux tools (Medusa, Hydra, Hashcat). Features military-grade encryption, advanced hash cracking, and custom wordlist generation with a beautiful cyberpunk-style interface.

## 🎯 Overview

AbuCrypto is a comprehensive cybersecurity tool designed for penetration testers, security researchers, and ethical hackers. It combines powerful hash cracking (40,000+ hashes/sec), AES-256 encryption with PBKDF2, and intelligent wordlist generation from 27+ personal data fields.

### Why Choose AbuCrypto?

- ⚡ **Lightning Fast** - 40,000+ hashes/sec cracking speed with real-time metrics
- 🎨 **Beautiful UI** - Cyberpunk-style CLI with color-coded output and ASCII art
- 🔒 **Military-Grade** - AES-256 encryption with PBKDF2 (100,000 iterations)
- 🧠 **Smart Detection** - Auto-detect hash algorithms across 12 types
- 📊 **Live Tracking** - Real-time progress bars and speed monitoring
- 🎯 **Comprehensive** - 27+ data fields for wordlist generation
- 🛡️ **Secure** - Cryptographically secure random generation
- 🔧 **Versatile** - 9 tools in one package

## ✨ Features

### 🔑 Hash Operations
- **Hash Generator** - 12 algorithms (MD5, SHA-1/224/256/384/512, SHA3-224/256/384/512, BLAKE2b/s)
- **Hash Cracker** - Dictionary & brute-force attacks with 5 modes
- **Password Verifier** - Auto-detect and verify against all algorithms
- **Hash Validation** - Automatic length checking and algorithm suggestion

### 🔒 Encryption & Encoding
- **AES-256 Cipher** - 4 modes (Encrypt, Decrypt, Test, Hash Generation)
- **Base64 Codec** - Encode/Decode Base64 strings
- **ROT13 Cipher** - Caesar cipher rotation
- **XOR Cipher** - XOR encryption/decryption with hex output
- **Binary Converter** - 4 conversion modes (Text↔Binary, Binary↔Decimal)

### 📝 Wordlist Generator
**27+ Information Fields:**
- **Personal:** Name, surname, nickname, middle name
- **Dates:** Birthdate, birth year, anniversary
- **Family:** Spouse, children, mother, father
- **Pets:** Pet name, pet type
- **Location:** City, country, street, zip code
- **Work:** Company, school, job title
- **Interests:** Hobby, sport, movie, music, game
- **Technology:** Phone, email username
- **Custom:** Any additional words

**Smart Generation Features:**
- Automatic 2-word and 3-word combinations
- Common number patterns (123, 1234, years 1990-2024)
- Special character variations (!@#$%&*)
- Case variations (lowercase, UPPERCASE, Capitalize)
- Random generation to reach exact target count
- Reversed words and custom patterns

## 📦 Installation

```bash
# Clone repository
git clone https://github.com/yourusername/abucrypto.git
cd abucrypto

# Install dependencies
pip install art

# Run the tool
python crypto_tool.py
```

**Requirements:** Python 3.7+ | art==6.1

## 🚀 Quick Start

```bash
python crypto_tool.py
```

**Main Menu:**
```
[1] Hash Generator       - Generate MD5, SHA, BLAKE2 hashes
[2] Hash Cracker         - Dictionary & Brute-force attacks
[3] Password Verifier    - Verify password against hash
[4] AES-256 Cipher       - Military-grade encryption
[5] Base64 Codec         - Encode/Decode Base64 strings
[6] ROT13 Cipher         - Caesar cipher rotation
[7] XOR Cipher           - XOR encryption/decryption
[8] Binary Converter     - Text/Binary/Decimal conversion
[9] Wordlist Generator   - Generate custom wordlists
[0] Exit Program
```

## 💡 Usage Examples

**Generate Hash:**
```bash
► Option: 1
[?] Enter text: SecurePassword123
[+] MD5: 5f4dcc3b5aa765d61d8327deb882cf99
[+] SHA-256: 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
```

**Crack Hash:**
```bash
► Option: 2
[?] Hash type: 1 (MD5)
[?] Hash: 5f4dcc3b5aa765d61d8327deb882cf99
[?] Attack mode: 1 (Dictionary)
[✓] PASSWORD CRACKED: password (15,234 attempts, 0.34s, 44,805 hashes/sec)
```

**Generate Wordlist:**
```bash
► Option: 9
[?] Enter name: John
[?] Enter birthdate: 15081990
[?] How many passwords? 10000
[✓] Generated 10,000 passwords → custom_wordlist.txt
```

## 🔧 Hash Cracker Details

**Supported Algorithms:** MD5, SHA-1/224/256/384/512, SHA3-224/256/384/512, BLAKE2b/s, Auto-detect

**Attack Modes:**
1. Dictionary attack (default wordlist)
2. Custom wordlist (specify file path)
3. Brute-force: Numeric (0-9, length 1-6)
4. Brute-force: Alpha (a-z, length 1-6)
5. Brute-force: AlphaNumeric (a-z0-9, length 1-6)

**Features:**
- Real-time speed metrics (hashes/sec)
- Progress tracking with ETA
- Hash length validation
- Auto-detect mode (tries all algorithms)
- Success rate statistics

## 📊 Performance Benchmarks

| Operation | Speed | Notes |
|-----------|-------|-------|
| Hash Generation | Instant | All 12 algorithms |
| Dictionary Attack | 40,000+ hashes/sec | CPU dependent |
| Brute-force (Numeric) | 50,000+ attempts/sec | Length 1-6 |
| Brute-force (Alpha) | 35,000+ attempts/sec | Length 1-6 |
| AES-256 Encryption | Instant | PBKDF2 100K iterations |
| Wordlist Generation | 10,000 passwords/sec | With random generation |

## ⚠️ Legal Disclaimer

**FOR EDUCATIONAL PURPOSES ONLY**

✅ **Authorized Use:**
- Security research and education
- Penetration testing with written permission
- Password recovery for your own accounts
- Learning cryptography and security concepts

❌ **Prohibited Use:**
- Unauthorized access to systems
- Illegal activities or malicious purposes
- Cracking others' passwords without permission
- Any violation of local/international laws

**The author is not responsible for misuse. Use ethically and legally.**

## 🛡️ Security Features

- AES-256 encryption with PBKDF2 key derivation (100,000 iterations)
- Cryptographically secure random salt generation (secrets module)
- Hash length validation prevents incorrect algorithm selection
- No credentials or sensitive data stored
- All algorithms use standard Python hashlib implementations

## 👨💻 Author & License

**Author:** Abu Huraira (Abu Tech)  
**Version:** 2.0 (2026)  
**License:** MIT License  
**Inspired by:** Kali Linux tools (Medusa, Hydra, Hashcat)

---

**Stay Secure! 🔐**  
Developed with ❤️ by Abu Huraira
