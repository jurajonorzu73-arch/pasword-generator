# 🔒 Secure Password Generator

A professional, high-security command-line password generator built with Python. This tool generates strong, randomized passwords utilizing uppercase and lowercase letters, digits, and special characters to mitigate brute-force and dictionary attacks.

## 🚀 Features
- Customizable Length: Choose password length (Minimum 8 characters for security compliance).
- Cryptographically Diverse: Automatically blends letters (`a-z`, `A-Z`), digits (`0-9`), and high-entropy punctuation marks.
- No Dependencies: Built entirely using Python's robust native core modules (`random` and `string`).

## 🛠️ Built With
- Python 3.x
- Core Libraries: random, string

## 💻 Code Architecture
The implementation uses strict input validation and leverages standard library structures:
- string.ascii_letters: Supplies uppercase and lowercase characters.
- string.digits: Standard numerical components.
- string.punctuation: High-entropy specialized symbols.
- random.sample(): Ensures dynamic, non-repeating character selection based on user-defined length.

## 📈 Sample Output
```text
--- Professional Parol Yaratuvchi tizim ---
Parol nechta belgidan iborat bo'lsin? (Kamida 8): 16

Siz uchun xavfsiz parol yaratildi:
E*voey,lKBQ:<2V/
--------------------------------------
