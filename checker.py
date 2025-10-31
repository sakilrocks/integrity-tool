
import hashlib
import sys
import os
from pathlib import Path


def compute_hash(filepath: str, algorithm: str = "sha256") -> str:
    """compute file hash using the chosen algorithm."""
    hash_func = hashlib.new(algorithm)
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_func.update(chunk)
    return hash_func.hexdigest()


def save_hash(filepath: str, hash_value: str, algorithm: str):
    """save hash to a .hash file."""
    with open(f"{filepath}.hash", "w") as f:
        f.write(f"{algorithm}:{hash_value}")
    print(f"hash saved to {filepath}.hash")


def read_saved_hash(filepath: str):
    """read saved hash file."""
    hash_file = f"{filepath}.hash"
    if not os.path.exists(hash_file):
        print("no hash file found.")
        sys.exit(1)
    with open(hash_file, "r") as f:
        alg, value = f.read().split(":")
    return alg, value.strip()


def hash_file(filepath: str):
    """generate hash for a file."""
    if not os.path.exists(filepath):
        print("file not found.")
        return
    algorithm = "sha256"
    print(f"computing {algorithm.upper()} hash for {filepath} ...")
    h = compute_hash(filepath, algorithm)
    print(f"{algorithm.upper()}: {h}")
    save_hash(filepath, h, algorithm)


def verify_file(filepath: str):
    """verify if file matches stored hash."""
    if not os.path.exists(filepath):
        print("file not found.")
        return
    alg, stored_hash = read_saved_hash(filepath)
    print(f"verifying {filepath} with {alg.upper()} ...")
    current_hash = compute_hash(filepath, alg)
    if current_hash == stored_hash:
        print("file integrity verified: it matches original hash")
    else:
        print("file integrity check failed. hash mismatch detected.")





def main():
    if len(sys.argv) < 3:
        print("usage:")
        print("  python3 checker.py hash <filename>")
        print("  python3 checker.py verify <filename>")
        sys.exit(1)

    command = sys.argv[1].lower()
    filename = sys.argv[2]

    if command == "hash":
        hash_file(filename)
    elif command == "verify":
        verify_file(filename)
    else:
        print("unknown command. Use 'hash' or 'verify'.")


if __name__ == "__main__":
    main()

    