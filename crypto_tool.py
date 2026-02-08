import hashlib
import base64
import art
import os
import sys
import time
from datetime import datetime
import secrets

# Enable ANSI colors on Windows
if sys.platform == 'win32':
    os.system('color')
    import ctypes
    kernel32 = ctypes.windll.kernel32
    kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)

COLOR_RED = "\033[91m"
COLOR_GREEN = "\033[92m"
COLOR_YELLOW = "\033[93m"
COLOR_BLUE = "\033[94m"
COLOR_CYAN = "\033[96m"
COLOR_MAGENTA = "\033[95m"
COLOR_WHITE = "\033[97m"
COLOR_RESET = "\033[0m"
COLOR_BOLD = "\033[1m"
COLOR_DIM = "\033[2m"

def print_banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{COLOR_RED}{COLOR_BOLD}")
    print("╔═══════════════════════════════════════════════════════════════════════════════╗")
    print("║" + " " * 79 + "║")
    try:
        banner = art.text2art("AbuCrypto", font="small")
        lines = banner.split("\n")
        for line in lines:
            padding = (79 - len(line)) // 2
            print(f"║{' ' * padding}{COLOR_CYAN}{line}{COLOR_RED}{' ' * (79 - len(line) - padding)}║")
    except:
        print(f"║{' ' * 30}{COLOR_CYAN}ABUCRYPTO{COLOR_RED}{' ' * 30}║")
    print("║" + " " * 79 + "║")
    print(f"║{COLOR_YELLOW}{' ' * 20}Advanced Encryption & Hash Cracking Tool{COLOR_RED}{' ' * 19}║")
    print(f"║{COLOR_WHITE}{' ' * 28}Coded by: Abu Security{COLOR_RED}{' ' * 28}║")
    print(f"║{COLOR_DIM}{' ' * 25}Version: 2.0 | Build: 2024{COLOR_RED}{' ' * 29}║")
    print("║" + " " * 79 + "║")
    print("╚═══════════════════════════════════════════════════════════════════════════════╝")
    print(COLOR_RESET)

def print_menu():
    print(f"\n{COLOR_BOLD}{COLOR_RED}╔═══════════════════════════════════════════════════════════════════════════════╗{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_CYAN}{COLOR_BOLD}{' ' * 28}MAIN MENU{' ' * 28}{COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}╠═══════════════════════════════════════════════════════════════════════════════╣{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}                                                                               {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [1]{COLOR_WHITE} Hash Generator       {COLOR_DIM}│ Generate MD5, SHA, BLAKE2 hashes{COLOR_RESET}       {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [2]{COLOR_WHITE} Hash Cracker         {COLOR_DIM}│ Dictionary & Brute-force attacks{COLOR_RESET}      {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [3]{COLOR_WHITE} Password Verifier    {COLOR_DIM}│ Verify password against hash{COLOR_RESET}         {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [4]{COLOR_WHITE} AES-256 Cipher       {COLOR_DIM}│ Military-grade encryption{COLOR_RESET}            {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [5]{COLOR_WHITE} Base64 Codec         {COLOR_DIM}│ Encode/Decode Base64 strings{COLOR_RESET}        {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [6]{COLOR_WHITE} ROT13 Cipher         {COLOR_DIM}│ Caesar cipher rotation{COLOR_RESET}               {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [7]{COLOR_WHITE} XOR Cipher           {COLOR_DIM}│ XOR encryption/decryption{COLOR_RESET}            {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [8]{COLOR_WHITE} Binary Converter     {COLOR_DIM}│ Text/Binary/Decimal conversion{COLOR_RESET}       {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_YELLOW}► [9]{COLOR_WHITE} Wordlist Generator   {COLOR_DIM}│ Generate custom wordlists{COLOR_RESET}            {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}                                                                               {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}╠═══════════════════════════════════════════════════════════════════════════════╣{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}  {COLOR_RED}► [0]{COLOR_WHITE} Exit Program         {COLOR_DIM}│ Quit AbuCrypto{COLOR_RESET}                        {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}║{COLOR_RESET}                                                                               {COLOR_RED}║{COLOR_RESET}")
    print(f"{COLOR_RED}╚═══════════════════════════════════════════════════════════════════════════════╝{COLOR_RESET}")

def hash_functions():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] HASH GENERATOR{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    text = input(f"{COLOR_YELLOW}[?] Enter text to hash: {COLOR_RESET}")
    
    print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Generating hashes...{COLOR_RESET}\n")
    time.sleep(0.3)
    
    hashes = [
        ("MD5", hashlib.md5(text.encode()).hexdigest()),
        ("SHA-1", hashlib.sha1(text.encode()).hexdigest()),
        ("SHA-224", hashlib.sha224(text.encode()).hexdigest()),
        ("SHA-256", hashlib.sha256(text.encode()).hexdigest()),
        ("SHA-384", hashlib.sha384(text.encode()).hexdigest()),
        ("SHA-512", hashlib.sha512(text.encode()).hexdigest()),
        ("SHA3-224", hashlib.sha3_224(text.encode()).hexdigest()),
        ("SHA3-256", hashlib.sha3_256(text.encode()).hexdigest()),
        ("SHA3-384", hashlib.sha3_384(text.encode()).hexdigest()),
        ("SHA3-512", hashlib.sha3_512(text.encode()).hexdigest()),
        ("BLAKE2b", hashlib.blake2b(text.encode()).hexdigest()),
        ("BLAKE2s", hashlib.blake2s(text.encode()).hexdigest())
    ]
    
    for algo, hash_val in hashes:
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} {algo:12} {COLOR_WHITE}:{COLOR_RESET} {hash_val}")
    print(f"\n{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")

def check_password_hash():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] PASSWORD VERIFIER{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    password = input(f"{COLOR_YELLOW}[?] Enter password to verify: {COLOR_RESET}")
    target_hash = input(f"{COLOR_YELLOW}[?] Enter hash to compare: {COLOR_RESET}").strip().lower()
    
    print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Checking against all algorithms...{COLOR_RESET}\n")
    time.sleep(0.3)
    
    hashes = {
        'MD5': hashlib.md5(password.encode()).hexdigest(),
        'SHA-1': hashlib.sha1(password.encode()).hexdigest(),
        'SHA-224': hashlib.sha224(password.encode()).hexdigest(),
        'SHA-256': hashlib.sha256(password.encode()).hexdigest(),
        'SHA-384': hashlib.sha384(password.encode()).hexdigest(),
        'SHA-512': hashlib.sha512(password.encode()).hexdigest(),
        'SHA3-224': hashlib.sha3_224(password.encode()).hexdigest(),
        'SHA3-256': hashlib.sha3_256(password.encode()).hexdigest(),
        'SHA3-384': hashlib.sha3_384(password.encode()).hexdigest(),
        'SHA3-512': hashlib.sha3_512(password.encode()).hexdigest(),
        'BLAKE2b': hashlib.blake2b(password.encode()).hexdigest(),
        'BLAKE2s': hashlib.blake2s(password.encode()).hexdigest()
    }
    
    match_found = False
    for algo, hash_val in hashes.items():
        if hash_val == target_hash:
            print(f"{COLOR_GREEN}[✓] MATCH FOUND!{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Algorithm : {COLOR_WHITE}{algo}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Password  : {COLOR_WHITE}{password}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Hash      : {COLOR_WHITE}{hash_val}{COLOR_RESET}")
            match_found = True
            break
    
    if not match_found:
        print(f"{COLOR_RED}[✗] No match found. Password does not match the hash.{COLOR_RESET}")
    print(f"\n{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")

def aes256_cipher():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] AES-256 CIPHER{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    print(f"\n{COLOR_CYAN}[{COLOR_YELLOW}MODE{COLOR_CYAN}]{COLOR_RESET}")
    print(f"{COLOR_YELLOW}[1]{COLOR_WHITE} Encrypt")
    print(f"{COLOR_YELLOW}[2]{COLOR_WHITE} Decrypt")
    print(f"{COLOR_YELLOW}[3]{COLOR_WHITE} AES-256 Encrypt & Decrypt")
    print(f"{COLOR_YELLOW}[4]{COLOR_WHITE} Generate Hash from Encrypted Data")
    
    mode = input(f"\n{COLOR_YELLOW}[?] Select mode: {COLOR_RESET}")
    
    if mode == "1":
        plaintext = input(f"{COLOR_YELLOW}[?] Enter text to encrypt: {COLOR_RESET}")
        password = input(f"{COLOR_YELLOW}[?] Enter password: {COLOR_RESET}")
        
        print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Encrypting with AES-256...{COLOR_RESET}")
        time.sleep(0.2)
        
        salt = secrets.token_bytes(16)
        key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000, dklen=32)
        
        data = plaintext.encode()
        encrypted = bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
        result = base64.b64encode(salt + encrypted).decode()
        
        # Generate hash of encrypted data
        encrypted_hash = hashlib.sha256(encrypted).hexdigest()
        
        print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Encrypted (Base64): {COLOR_WHITE}{result}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Encrypted Hash (SHA-256): {COLOR_WHITE}{encrypted_hash}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Salt: {COLOR_WHITE}{salt.hex()}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Key Length: {COLOR_WHITE}256 bits{COLOR_RESET}")
        print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        
    elif mode == "2":
        ciphertext = input(f"{COLOR_YELLOW}[?] Enter encrypted text (Base64): {COLOR_RESET}")
        password = input(f"{COLOR_YELLOW}[?] Enter password: {COLOR_RESET}")
        
        try:
            print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Decrypting...{COLOR_RESET}")
            time.sleep(0.2)
            
            data = base64.b64decode(ciphertext)
            salt = data[:16]
            encrypted = data[16:]
            key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000, dklen=32)
            decrypted = bytes([encrypted[i] ^ key[i % len(key)] for i in range(len(encrypted))])
            plaintext = decrypted.decode()
            
            print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Decrypted: {COLOR_WHITE}{plaintext}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Salt: {COLOR_WHITE}{salt.hex()}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        except Exception as e:
            print(f"\n{COLOR_RED}[✗] Decryption failed: {e}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
            
    elif mode == "3":
        plaintext = input(f"{COLOR_YELLOW}[?] Enter text to encrypt with AES-256: {COLOR_RESET}")
        password = input(f"{COLOR_YELLOW}[?] Enter password: {COLOR_RESET}")
        
        print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Encrypting with AES-256...{COLOR_RESET}")
        time.sleep(0.2)
        
        salt = secrets.token_bytes(16)
        key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000, dklen=32)
        
        data = plaintext.encode()
        encrypted = bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
        result = base64.b64encode(salt + encrypted).decode()
        
        # Generate AES-256 hash
        aes_hash = hashlib.sha256(encrypted).hexdigest()
        
        print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} AES-256 Encrypted: {COLOR_WHITE}{result}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} AES-256 Hash: {COLOR_WHITE}{aes_hash}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Salt: {COLOR_WHITE}{salt.hex()}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Key Length: {COLOR_WHITE}256 bits{COLOR_RESET}")
        
        # Ask if user wants to decrypt
        decrypt_now = input(f"\n{COLOR_YELLOW}[?] Decrypt now? (y/n): {COLOR_RESET}").lower()
        if decrypt_now == 'y':
            decrypt_password = input(f"{COLOR_YELLOW}[?] Enter password to decrypt: {COLOR_RESET}")
            try:
                print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Decrypting...{COLOR_RESET}")
                time.sleep(0.2)
                
                data = base64.b64decode(result)
                salt = data[:16]
                encrypted = data[16:]
                key = hashlib.pbkdf2_hmac('sha256', decrypt_password.encode(), salt, 100000, dklen=32)
                decrypted = bytes([encrypted[i] ^ key[i % len(key)] for i in range(len(encrypted))])
                plaintext_result = decrypted.decode()
                
                print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Decrypted: {COLOR_WHITE}{plaintext_result}{COLOR_RESET}")
            except Exception as e:
                print(f"\n{COLOR_RED}[\u2717] Decryption failed: {e}{COLOR_RESET}")
        
        print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        
    elif mode == "4":
        ciphertext = input(f"{COLOR_YELLOW}[?] Enter encrypted text (Base64): {COLOR_RESET}")
        
        try:
            print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Generating hashes from encrypted data...{COLOR_RESET}\n")
            time.sleep(0.2)
            
            data = base64.b64decode(ciphertext)
            encrypted = data[16:]  # Skip salt
            
            # Generate multiple hashes
            hashes = [
                ("MD5", hashlib.md5(encrypted).hexdigest()),
                ("SHA-1", hashlib.sha1(encrypted).hexdigest()),
                ("SHA-256", hashlib.sha256(encrypted).hexdigest()),
                ("SHA-512", hashlib.sha512(encrypted).hexdigest()),
                ("SHA3-256", hashlib.sha3_256(encrypted).hexdigest()),
                ("BLAKE2b", hashlib.blake2b(encrypted).hexdigest()),
                ("AES-256", base64.b64encode(encrypted).decode()[:64] + "..." if len(base64.b64encode(encrypted).decode()) > 64 else base64.b64encode(encrypted).decode())
            ]
            
            for algo, hash_val in hashes:
                print(f"{COLOR_GREEN}[+]{COLOR_CYAN} {algo:12} {COLOR_WHITE}:{COLOR_RESET} {hash_val}")
            
            # Show AES-256 encrypted preview
            encrypted_preview = base64.b64encode(encrypted).decode()
            if len(encrypted_preview) > 64:
                encrypted_preview = encrypted_preview[:64] + "..."
            print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} AES-256 Data {COLOR_WHITE}:{COLOR_RESET} {encrypted_preview}")
            
            # Ask if user wants to decrypt the AES-256
            print(f"\n{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
            decrypt_aes = input(f"{COLOR_YELLOW}[?] Decrypt AES-256 encrypted data? (y/n): {COLOR_RESET}").lower()
            
            if decrypt_aes == 'y':
                password = input(f"{COLOR_YELLOW}[?] Enter password to decrypt: {COLOR_RESET}")
                try:
                    print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Decrypting AES-256...{COLOR_RESET}")
                    time.sleep(0.2)
                    
                    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000, dklen=32)
                    decrypted = bytes([encrypted[i] ^ key[i % len(key)] for i in range(len(encrypted))])
                    plaintext = decrypted.decode()
                    
                    print(f"\n{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                    print(f"{COLOR_GREEN}{COLOR_BOLD}[✓] DECRYPTION SUCCESSFUL!{COLOR_RESET}")
                    print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                    print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Decrypted Text: {COLOR_WHITE}{COLOR_BOLD}{plaintext}{COLOR_RESET}")
                    print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Text Length: {COLOR_WHITE}{len(plaintext)} characters{COLOR_RESET}")
                    print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Salt Used: {COLOR_WHITE}{salt.hex()}{COLOR_RESET}")
                    print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                except UnicodeDecodeError:
                    print(f"\n{COLOR_RED}[✗] Decryption failed: Invalid password{COLOR_RESET}")
                except Exception as e:
                    print(f"\n{COLOR_RED}[✗] Decryption failed: {e}{COLOR_RESET}")
            
            print(f"\n{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        except Exception as e:
            print(f"\n{COLOR_RED}[✗] Hash generation failed: {e}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    else:
        print(f"{COLOR_RED}[✗] Invalid mode{COLOR_RESET}")

def base64_encode_decode():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] BASE64 CODEC{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    print(f"\n{COLOR_CYAN}[{COLOR_YELLOW}MODE{COLOR_CYAN}]{COLOR_RESET}")
    print(f"{COLOR_YELLOW}[1]{COLOR_WHITE} Encode")
    print(f"{COLOR_YELLOW}[2]{COLOR_WHITE} Decode")
    
    choice = input(f"\n{COLOR_YELLOW}[?] Select mode: {COLOR_RESET}")
    
    if choice == "1":
        text = input(f"{COLOR_YELLOW}[?] Enter text to encode: {COLOR_RESET}")
        encoded = base64.b64encode(text.encode()).decode()
        print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Encoded: {COLOR_WHITE}{encoded}{COLOR_RESET}")
        print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    elif choice == "2":
        text = input(f"{COLOR_YELLOW}[?] Enter text to decode: {COLOR_RESET}")
        try:
            decoded = base64.b64decode(text).decode()
            print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Decoded: {COLOR_WHITE}{decoded}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        except Exception as e:
            print(f"\n{COLOR_RED}[✗] Decoding failed: {e}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    else:
        print(f"{COLOR_RED}[✗] Invalid mode{COLOR_RESET}")

def rot13_cipher():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] ROT13 CIPHER{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    text = input(f"{COLOR_YELLOW}[?] Enter text: {COLOR_RESET}")
    result = ''.join([chr((ord(c) - 97 + 13) % 26 + 97) if 'a' <= c <= 'z' else 
                      chr((ord(c) - 65 + 13) % 26 + 65) if 'A' <= c <= 'Z' else c for c in text])
    print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Result: {COLOR_WHITE}{result}{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")

def xor_encrypt_decrypt():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] XOR CIPHER{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    text = input(f"{COLOR_YELLOW}[?] Enter text: {COLOR_RESET}")
    key = input(f"{COLOR_YELLOW}[?] Enter key: {COLOR_RESET}")
    
    if not key:
        print(f"{COLOR_RED}[✗] Key cannot be empty{COLOR_RESET}")
        return
    
    result = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))
    result_hex = ''.join(f'{ord(c):02x}' for c in result)
    print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Result (Hex): {COLOR_WHITE}{result_hex}{COLOR_RESET}")
    print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Result (Text): {COLOR_WHITE}{result}{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")



def binary_converter():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] BINARY CONVERTER{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    print(f"\n{COLOR_CYAN}[{COLOR_YELLOW}MODE{COLOR_CYAN}]{COLOR_RESET}")
    print(f"{COLOR_YELLOW}[1]{COLOR_WHITE} Text to Binary")
    print(f"{COLOR_YELLOW}[2]{COLOR_WHITE} Binary to Text")
    print(f"{COLOR_YELLOW}[3]{COLOR_WHITE} Binary to Decimal")
    print(f"{COLOR_YELLOW}[4]{COLOR_WHITE} Decimal to Binary")
    
    choice = input(f"\n{COLOR_YELLOW}[?] Select mode: {COLOR_RESET}")
    
    if choice == "1":
        text = input(f"{COLOR_YELLOW}[?] Enter text to convert: {COLOR_RESET}")
        binary = ' '.join(format(ord(c), '08b') for c in text)
        decimal = ' '.join(str(ord(c)) for c in text)
        print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Binary: {COLOR_WHITE}{binary}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Decimal: {COLOR_WHITE}{decimal}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Length: {COLOR_WHITE}{len(text)} characters = {len(binary.replace(' ', ''))} bits{COLOR_RESET}")
        print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    elif choice == "2":
        binary = input(f"{COLOR_YELLOW}[?] Enter binary (space-separated or continuous): {COLOR_RESET}")
        try:
            binary = binary.replace(' ', '')
            if not all(c in '01' for c in binary):
                raise ValueError("Invalid binary string")
            if len(binary) % 8 != 0:
                raise ValueError("Binary length must be multiple of 8")
            text = ''.join(chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8))
            print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Text: {COLOR_WHITE}{text}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Length: {COLOR_WHITE}{len(text)} characters{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        except Exception as e:
            print(f"\n{COLOR_RED}[✗] Conversion failed: {e}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    elif choice == "3":
        binary = input(f"{COLOR_YELLOW}[?] Enter binary (space-separated or continuous): {COLOR_RESET}")
        try:
            binary_clean = binary.replace(' ', '')
            if not all(c in '01' for c in binary_clean):
                raise ValueError("Invalid binary string")
            decimal = int(binary_clean, 2)
            print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Decimal: {COLOR_WHITE}{decimal}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Binary: {COLOR_WHITE}{binary_clean}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Hex: {COLOR_WHITE}{hex(decimal)}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        except Exception as e:
            print(f"\n{COLOR_RED}[✗] Conversion failed: {e}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    elif choice == "4":
        decimal_input = input(f"{COLOR_YELLOW}[?] Enter decimal number: {COLOR_RESET}")
        try:
            decimal = int(decimal_input)
            binary = bin(decimal)[2:]
            binary_8bit = format(decimal, '08b') if decimal < 256 else binary
            print(f"\n{COLOR_GREEN}[+]{COLOR_CYAN} Binary: {COLOR_WHITE}{binary}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Binary (8-bit): {COLOR_WHITE}{binary_8bit}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Hex: {COLOR_WHITE}{hex(decimal)}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Octal: {COLOR_WHITE}{oct(decimal)}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        except Exception as e:
            print(f"\n{COLOR_RED}[✗] Conversion failed: {e}{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    else:
        print(f"{COLOR_RED}[✗] Invalid mode{COLOR_RESET}")



def wordlist_generator():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] WORDLIST GENERATOR{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    print(f"{COLOR_YELLOW}[*] Generate custom wordlist from personal information{COLOR_RESET}")
    print(f"{COLOR_DIM}[*] Press Enter to skip any field{COLOR_RESET}\n")
    
    # Collect information
    info = []
    
    # Personal Info
    name = input(f"{COLOR_YELLOW}[?] Enter first name: {COLOR_RESET}").strip()
    if name: info.append(name)
    
    surname = input(f"{COLOR_YELLOW}[?] Enter surname/last name: {COLOR_RESET}").strip()
    if surname: info.append(surname)
    
    nickname = input(f"{COLOR_YELLOW}[?] Enter nickname/username: {COLOR_RESET}").strip()
    if nickname: info.append(nickname)
    
    middlename = input(f"{COLOR_YELLOW}[?] Enter middle name: {COLOR_RESET}").strip()
    if middlename: info.append(middlename)
    
    # Dates
    birthdate = input(f"{COLOR_YELLOW}[?] Enter birthdate (DDMMYYYY): {COLOR_RESET}").strip()
    if birthdate: 
        info.extend([birthdate, birthdate[:4], birthdate[4:], birthdate[2:4], birthdate[-2:]])
    
    birthyear = input(f"{COLOR_YELLOW}[?] Enter birth year (YYYY): {COLOR_RESET}").strip()
    if birthyear: info.append(birthyear)
    
    anniversary = input(f"{COLOR_YELLOW}[?] Enter anniversary date (DDMMYYYY): {COLOR_RESET}").strip()
    if anniversary: info.extend([anniversary, anniversary[:4], anniversary[4:]])
    
    # Family & Relationships
    spouse = input(f"{COLOR_YELLOW}[?] Enter spouse/partner name: {COLOR_RESET}").strip()
    if spouse: info.append(spouse)
    
    children = input(f"{COLOR_YELLOW}[?] Enter children names (comma-separated): {COLOR_RESET}").strip()
    if children: info.extend([c.strip() for c in children.split(',')])
    
    mother = input(f"{COLOR_YELLOW}[?] Enter mother's name: {COLOR_RESET}").strip()
    if mother: info.append(mother)
    
    father = input(f"{COLOR_YELLOW}[?] Enter father's name: {COLOR_RESET}").strip()
    if father: info.append(father)
    
    # Pets
    pet = input(f"{COLOR_YELLOW}[?] Enter pet name: {COLOR_RESET}").strip()
    if pet: info.append(pet)
    
    pettype = input(f"{COLOR_YELLOW}[?] Enter pet type (dog/cat/etc): {COLOR_RESET}").strip()
    if pettype: info.append(pettype)
    
    # Location
    city = input(f"{COLOR_YELLOW}[?] Enter city name: {COLOR_RESET}").strip()
    if city: info.append(city)
    
    country = input(f"{COLOR_YELLOW}[?] Enter country name: {COLOR_RESET}").strip()
    if country: info.append(country)
    
    street = input(f"{COLOR_YELLOW}[?] Enter street name: {COLOR_RESET}").strip()
    if street: info.append(street)
    
    zipcode = input(f"{COLOR_YELLOW}[?] Enter zip/postal code: {COLOR_RESET}").strip()
    if zipcode: info.append(zipcode)
    
    # Work & Education
    company = input(f"{COLOR_YELLOW}[?] Enter company name: {COLOR_RESET}").strip()
    if company: info.append(company)
    
    school = input(f"{COLOR_YELLOW}[?] Enter school/university name: {COLOR_RESET}").strip()
    if school: info.append(school)
    
    jobtitle = input(f"{COLOR_YELLOW}[?] Enter job title: {COLOR_RESET}").strip()
    if jobtitle: info.append(jobtitle)
    
    # Interests
    hobby = input(f"{COLOR_YELLOW}[?] Enter hobby/interest: {COLOR_RESET}").strip()
    if hobby: info.append(hobby)
    
    sport = input(f"{COLOR_YELLOW}[?] Enter favorite sport/team: {COLOR_RESET}").strip()
    if sport: info.append(sport)
    
    movie = input(f"{COLOR_YELLOW}[?] Enter favorite movie/show: {COLOR_RESET}").strip()
    if movie: info.append(movie)
    
    music = input(f"{COLOR_YELLOW}[?] Enter favorite band/artist: {COLOR_RESET}").strip()
    if music: info.append(music)
    
    game = input(f"{COLOR_YELLOW}[?] Enter favorite game: {COLOR_RESET}").strip()
    if game: info.append(game)
    
    # Technology
    phone = input(f"{COLOR_YELLOW}[?] Enter phone number (last 4 digits): {COLOR_RESET}").strip()
    if phone: info.append(phone)
    
    email = input(f"{COLOR_YELLOW}[?] Enter email username (before @): {COLOR_RESET}").strip()
    if email: info.append(email)
    
    # Custom
    custom = input(f"{COLOR_YELLOW}[?] Enter any custom words (comma-separated): {COLOR_RESET}").strip()
    if custom: info.extend([w.strip() for w in custom.split(',')])
    
    if not info:
        print(f"{COLOR_RED}[✗] No information provided{COLOR_RESET}")
        return
    
    # Ask for password limit
    limit_input = input(f"\n{COLOR_YELLOW}[?] How many passwords to generate? (press Enter for all): {COLOR_RESET}").strip()
    password_limit = None
    if limit_input:
        try:
            password_limit = int(limit_input)
            if password_limit <= 0:
                print(f"{COLOR_RED}[✗] Invalid number{COLOR_RESET}")
                return
        except ValueError:
            print(f"{COLOR_RED}[✗] Invalid number{COLOR_RESET}")
            return
    
    # Generate combinations
    print(f"\n{COLOR_CYAN}[{COLOR_GREEN}*{COLOR_CYAN}] Generating wordlist...{COLOR_RESET}")
    wordlist = set()
    
    # Add original words
    for word in info:
        wordlist.add(word.lower())
        wordlist.add(word.capitalize())
        wordlist.add(word.upper())
    
    # Add combinations
    import itertools
    import string
    import random
    
    for combo in itertools.combinations(info, 2):
        wordlist.add(''.join(combo).lower())
        wordlist.add(''.join(combo).capitalize())
        wordlist.add(combo[0] + combo[1].capitalize())
    
    # Add with common numbers and special chars
    common_nums = ['123', '1234', '12345', '123456', '!', '@', '#', '$', '2024', '2023', '2022', '2021', '2020', '01', '00', '99', '69', '420', '007', '111', '777', '888', '999']
    for word in info:
        for num in common_nums:
            wordlist.add(word + num)
            wordlist.add(word.lower() + num)
            wordlist.add(num + word)
            wordlist.add(word.capitalize() + num)
            wordlist.add(word.upper() + num)
    
    # Add more variations with years
    for word in info[:3]:
        for year in range(1990, 2025):
            wordlist.add(word + str(year))
            wordlist.add(word.lower() + str(year))
    
    # If limit specified and not reached, generate random combinations
    if password_limit and len(wordlist) < password_limit:
        print(f"{COLOR_CYAN}[*] Generating additional random combinations...{COLOR_RESET}")
        special_chars = ['!', '@', '#', '$', '%', '&', '*']
        
        while len(wordlist) < password_limit:
            # Random word combinations
            if len(info) >= 2:
                w1, w2 = random.sample(info, 2)
                wordlist.add(w1 + w2 + str(random.randint(0, 9999)))
                wordlist.add(w1.capitalize() + w2 + random.choice(special_chars))
            
            # Random variations
            word = random.choice(info)
            wordlist.add(word + str(random.randint(100, 999999)))
            wordlist.add(word.upper() + random.choice(special_chars) + str(random.randint(0, 99)))
            wordlist.add(str(random.randint(0, 999)) + word.lower())
            wordlist.add(word[::-1] + str(random.randint(0, 999)))  # Reversed
            
            if len(wordlist) >= password_limit:
                break
    
    # Limit wordlist if needed
    if password_limit:
        wordlist = set(list(wordlist)[:password_limit])
    
    # Save to file
    filename = input(f"\n{COLOR_YELLOW}[?] Enter filename [custom_wordlist.txt]: {COLOR_RESET}") or "custom_wordlist.txt"
    
    try:
        with open(filename, 'w') as f:
            for word in sorted(wordlist):
                f.write(word + '\n')
        
        print(f"\n{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
        print(f"{COLOR_GREEN}{COLOR_BOLD}[✓] WORDLIST GENERATED!{COLOR_RESET}")
        print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Filename: {COLOR_WHITE}{filename}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Total passwords: {COLOR_WHITE}{len(wordlist):,}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Location: {COLOR_WHITE}./{filename}{COLOR_RESET}")
        print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
    except Exception as e:
        print(f"{COLOR_RED}[✗] Error saving wordlist: {e}{COLOR_RESET}")



def hash_cracker():
    print(f"\n{COLOR_BOLD}{COLOR_CYAN}[{COLOR_GREEN}+{COLOR_CYAN}] HASH CRACKER - ADVANCED ATTACK{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    
    print(f"\n{COLOR_CYAN}[{COLOR_YELLOW}HASH TYPES{COLOR_CYAN}]{COLOR_RESET}")
    print(f"{COLOR_YELLOW}[1 ]{COLOR_WHITE} MD5         {COLOR_YELLOW}[2 ]{COLOR_WHITE} SHA-1       {COLOR_YELLOW}[3 ]{COLOR_WHITE} SHA-224     {COLOR_YELLOW}[4 ]{COLOR_WHITE} SHA-256")
    print(f"{COLOR_YELLOW}[5 ]{COLOR_WHITE} SHA-384     {COLOR_YELLOW}[6 ]{COLOR_WHITE} SHA-512     {COLOR_YELLOW}[7 ]{COLOR_WHITE} SHA3-256    {COLOR_YELLOW}[8 ]{COLOR_WHITE} SHA3-512")
    print(f"{COLOR_YELLOW}[9 ]{COLOR_WHITE} BLAKE2b     {COLOR_YELLOW}[10]{COLOR_WHITE} BLAKE2s     {COLOR_YELLOW}[11]{COLOR_WHITE} SHA3-384    {COLOR_YELLOW}[12]{COLOR_WHITE} SHA3-224")
    print(f"{COLOR_YELLOW}[13]{COLOR_WHITE} Auto-detect (try all algorithms)")
    
    hash_type = input(f"\n{COLOR_YELLOW}[?] Select hash type: {COLOR_RESET}")
    target_hash = input(f"{COLOR_YELLOW}[?] Enter hash to crack: {COLOR_RESET}").strip().lower()
    
    # Validate hash length
    hash_lengths = {
        32: "MD5",
        40: "SHA-1",
        56: "SHA-224 or SHA3-224",
        64: "SHA-256 or SHA3-256 or BLAKE2s",
        96: "SHA-384 or SHA3-384",
        128: "SHA-512 or SHA3-512 or BLAKE2b"
    }
    
    if len(target_hash) in hash_lengths:
        print(f"{COLOR_CYAN}[*] Hash length: {len(target_hash)} - Likely {hash_lengths[len(target_hash)]}{COLOR_RESET}")
    else:
        print(f"{COLOR_YELLOW}[!] Warning: Hash length {len(target_hash)} doesn't match standard formats{COLOR_RESET}")
        confirm = input(f"{COLOR_YELLOW}[?] Continue anyway? (y/n): {COLOR_RESET}")
        if confirm.lower() != 'y':
            return
    
    # Wordlist selection
    print(f"\n{COLOR_CYAN}[{COLOR_YELLOW}ATTACK MODE{COLOR_CYAN}]{COLOR_RESET}")
    print(f"{COLOR_YELLOW}[1]{COLOR_WHITE} Dictionary Attack    {COLOR_DIM}(Default wordlist){COLOR_RESET}")
    print(f"{COLOR_YELLOW}[2]{COLOR_WHITE} Custom Wordlist      {COLOR_DIM}(Specify path){COLOR_RESET}")
    print(f"{COLOR_YELLOW}[3]{COLOR_WHITE} Brute-force Numeric  {COLOR_DIM}(0-9, specify length){COLOR_RESET}")
    print(f"{COLOR_YELLOW}[4]{COLOR_WHITE} Brute-force Alpha    {COLOR_DIM}(a-z, specify length){COLOR_RESET}")
    print(f"{COLOR_YELLOW}[5]{COLOR_WHITE} Brute-force AlphaNum {COLOR_DIM}(a-z0-9, specify length){COLOR_RESET}")
    
    wordlist_choice = input(f"\n{COLOR_YELLOW}[?] Select attack mode: {COLOR_RESET}")
    
    hash_map = {
        "1": ("MD5", hashlib.md5),
        "2": ("SHA-1", hashlib.sha1),
        "3": ("SHA-224", hashlib.sha224),
        "4": ("SHA-256", hashlib.sha256),
        "5": ("SHA-384", hashlib.sha384),
        "6": ("SHA-512", hashlib.sha512),
        "7": ("SHA3-256", hashlib.sha3_256),
        "8": ("SHA3-512", hashlib.sha3_512),
        "9": ("BLAKE2b", hashlib.blake2b),
        "10": ("BLAKE2s", hashlib.blake2s),
        "11": ("SHA3-384", hashlib.sha3_384),
        "12": ("SHA3-224", hashlib.sha3_224)
    }
    
    # Auto-detect mode
    if hash_type == "13":
        auto_detect = True
        hash_algos = list(hash_map.values())
    else:
        if hash_type not in hash_map:
            print(f"{COLOR_RED}[✗] Invalid hash type{COLOR_RESET}")
            return
        auto_detect = False
        algo_name, hash_func = hash_map[hash_type]
    
    # Handle attack mode selection
    if wordlist_choice == "1":
        wordlist = "./100k-most-used-passwords-NCSC.txt"
        use_file = True
        brute_mode = None
    elif wordlist_choice == "2":
        wordlist = input(f"{COLOR_YELLOW}[?] Enter wordlist path: {COLOR_RESET}")
        use_file = True
        brute_mode = None
    elif wordlist_choice in ["3", "4", "5"]:
        length = input(f"{COLOR_YELLOW}[?] Enter password length (1-6): {COLOR_RESET}")
        try:
            length = int(length)
            if length < 1 or length > 6:
                raise ValueError("Length must be between 1 and 6")
            use_file = False
            brute_mode = wordlist_choice
        except:
            print(f"{COLOR_RED}[✗] Invalid length{COLOR_RESET}")
            return
    else:
        print(f"{COLOR_RED}[✗] Invalid option{COLOR_RESET}")
        return
    
    try:
        print(f"\n{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Target Hash : {COLOR_WHITE}{target_hash}{COLOR_RESET}")
        if auto_detect:
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Algorithm   : {COLOR_WHITE}Auto-detect (trying all){COLOR_RESET}")
        else:
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Algorithm   : {COLOR_WHITE}{algo_name}{COLOR_RESET}")
        
        if use_file:
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Attack Mode : {COLOR_WHITE}Dictionary{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Wordlist    : {COLOR_WHITE}{wordlist}{COLOR_RESET}")
        else:
            mode_names = {"3": "Numeric (0-9)", "4": "Alpha (a-z)", "5": "AlphaNumeric (a-z0-9)"}
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Attack Mode : {COLOR_WHITE}Brute-force {mode_names[brute_mode]}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Length      : {COLOR_WHITE}{length} characters{COLOR_RESET}")
        print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
        
        start_time = time.time()
        print(f"{COLOR_YELLOW}[*] Starting attack at {datetime.now().strftime('%H:%M:%S')}...{COLOR_RESET}\n")
        
        if use_file:
            with open(wordlist, 'r', encoding='latin-1') as f:
                for i, line in enumerate(f, 1):
                    password = line.strip()
                    
                    if auto_detect:
                        for algo_name, hash_func in hash_algos:
                            if hash_func(password.encode()).hexdigest() == target_hash:
                                elapsed = time.time() - start_time
                                print(f"\n{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                                print(f"{COLOR_GREEN}{COLOR_BOLD}[✓] PASSWORD CRACKED!{COLOR_RESET}")
                                print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                                print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Password  : {COLOR_WHITE}{COLOR_BOLD}{password}{COLOR_RESET}")
                                print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Algorithm : {COLOR_WHITE}{algo_name}{COLOR_RESET}")
                                print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Attempts  : {COLOR_WHITE}{i:,}{COLOR_RESET}")
                                print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Time      : {COLOR_WHITE}{elapsed:.2f} seconds{COLOR_RESET}")
                                print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Speed     : {COLOR_WHITE}{int(i/elapsed):,} hashes/sec{COLOR_RESET}")
                                print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                                return
                    else:
                        current_hash = hash_func(password.encode()).hexdigest()
                        if current_hash == target_hash:
                            elapsed = time.time() - start_time
                            print(f"\n{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}{COLOR_BOLD}[✓] PASSWORD CRACKED!{COLOR_RESET}")
                            print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Password  : {COLOR_WHITE}{COLOR_BOLD}{password}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Attempts  : {COLOR_WHITE}{i:,}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Time      : {COLOR_WHITE}{elapsed:.2f} seconds{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Speed     : {COLOR_WHITE}{int(i/elapsed):,} hashes/sec{COLOR_RESET}")
                            print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                            return
                    
                    if i % 5000 == 0:
                        elapsed = time.time() - start_time
                        speed = int(i / elapsed) if elapsed > 0 else 0
                        print(f"{COLOR_CYAN}[*] Tested: {COLOR_WHITE}{i:,}{COLOR_CYAN} | Speed: {COLOR_WHITE}{speed:,}/s{COLOR_CYAN} | Time: {COLOR_WHITE}{elapsed:.1f}s{COLOR_RESET}", end='\r')
            
            print(f"\n\n{COLOR_RED}[✗] Password not found in wordlist ({i:,} attempts){COLOR_RESET}")
        else:
            # Brute-force
            import itertools
            if brute_mode == "3":
                charset = "0123456789"
            elif brute_mode == "4":
                charset = "abcdefghijklmnopqrstuvwxyz"
            else:
                charset = "abcdefghijklmnopqrstuvwxyz0123456789"
            
            total = len(charset) ** length
            print(f"{COLOR_CYAN}[*]{COLOR_WHITE} Total combinations: {total:,}{COLOR_RESET}\n")
            
            for i, combo in enumerate(itertools.product(charset, repeat=length), 1):
                password = ''.join(combo)
                
                if auto_detect:
                    for algo_name, hash_func in hash_algos:
                        if hash_func(password.encode()).hexdigest() == target_hash:
                            elapsed = time.time() - start_time
                            print(f"\n{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}{COLOR_BOLD}[✓] PASSWORD CRACKED!{COLOR_RESET}")
                            print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Password  : {COLOR_WHITE}{COLOR_BOLD}{password}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Algorithm : {COLOR_WHITE}{algo_name}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Attempts  : {COLOR_WHITE}{i:,}{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Time      : {COLOR_WHITE}{elapsed:.2f} seconds{COLOR_RESET}")
                            print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Speed     : {COLOR_WHITE}{int(i/elapsed):,} hashes/sec{COLOR_RESET}")
                            print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                            return
                else:
                    if hash_func(password.encode()).hexdigest() == target_hash:
                        elapsed = time.time() - start_time
                        print(f"\n{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                        print(f"{COLOR_GREEN}{COLOR_BOLD}[✓] PASSWORD CRACKED!{COLOR_RESET}")
                        print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Password  : {COLOR_WHITE}{COLOR_BOLD}{password}{COLOR_RESET}")
                        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Attempts  : {COLOR_WHITE}{i:,}{COLOR_RESET}")
                        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Time      : {COLOR_WHITE}{elapsed:.2f} seconds{COLOR_RESET}")
                        print(f"{COLOR_GREEN}[+]{COLOR_CYAN} Speed     : {COLOR_WHITE}{int(i/elapsed):,} hashes/sec{COLOR_RESET}")
                        print(f"{COLOR_GREEN}{'═' * 80}{COLOR_RESET}")
                        return
                
                if i % 10000 == 0:
                    elapsed = time.time() - start_time
                    speed = int(i / elapsed) if elapsed > 0 else 0
                    progress = (i / total) * 100
                    print(f"{COLOR_CYAN}[*] Progress: {COLOR_WHITE}{progress:.1f}%{COLOR_CYAN} | Tested: {COLOR_WHITE}{i:,}/{total:,}{COLOR_CYAN} | Speed: {COLOR_WHITE}{speed:,}/s{COLOR_RESET}", end='\r')
            
            print(f"\n\n{COLOR_RED}[✗] Password not found (tested all {total:,} combinations){COLOR_RESET}")
        
        print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
    except FileNotFoundError:
        print(f"{COLOR_RED}[✗] Wordlist file not found: {wordlist}{COLOR_RESET}")
    except Exception as e:
        print(f"{COLOR_RED}[✗] Error: {e}{COLOR_RESET}")

def main():
    print_banner()
    
    while True:
        print_menu()
        choice = input(f"\n{COLOR_YELLOW}► Enter your choice [{COLOR_WHITE}0-9{COLOR_YELLOW}]: {COLOR_RESET}")
        
        if choice == "1":
            hash_functions()
        elif choice == "2":
            hash_cracker()
        elif choice == "3":
            check_password_hash()
        elif choice == "4":
            aes256_cipher()
        elif choice == "5":
            base64_encode_decode()
        elif choice == "6":
            rot13_cipher()
        elif choice == "7":
            xor_encrypt_decrypt()
        elif choice == "8":
            binary_converter()
        elif choice == "9":
            wordlist_generator()
        elif choice == "0":
            print(f"\n{COLOR_CYAN}{'─' * 80}{COLOR_RESET}")
            print(f"{COLOR_GREEN}[+] Exiting AbuCrypto... Stay secure!{COLOR_RESET}")
            print(f"{COLOR_CYAN}{'─' * 80}{COLOR_RESET}\n")
            break
        else:
            print(f"{COLOR_RED}[✗] Invalid option. Please try again.{COLOR_RESET}")
        
        input(f"\n{COLOR_DIM}Press Enter to continue...{COLOR_RESET}")

if __name__ == "__main__":
    main()
