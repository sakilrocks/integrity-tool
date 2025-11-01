# integrity-tool

A Python CLI tool to generate and verify file hashes using algorithms like *SHA256*, *SHA512*, or *MD5*.  
It helps you ensure that files haven’t been modified, corrupted, or tampered with ideal for verifying downloaded files, backups, and secure data storage.

---

## Features

- Generate and save file hashes  
- Verify file integrity later using saved hash files  
- Supports multiple hashing algorithms (SHA256, SHA512, MD5)  

---

## Project Structure

```
integrity-tool/
├── checker.py
├── requirements.txt
└── README.md
```

## How It Works

```
- When you run hash <file> -> it calculates the file’s SHA256 hash and saves it in <file>.hash     
- When you run verify <file> -> it recomputes the hash and compares it with the saved value     
        if both match -> file is intact      
        if not -> file has been altered or corrupted   
```
---

## Usage

- Generate a Hash
```
python3 checker.py hash <filename>
```

- Verify File Integrity
```
python3 checker.py verify <filename>
```

