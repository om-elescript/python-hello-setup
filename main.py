def greet(name: str = "Om") -> str:
    clean = name.strip()
    if not clean:
        raise ValueError("name cannot be empty")
    return f"Namaskar, {clean} — Python 3.14 & uv ready!"

def main():
    print(greet())

if __name__ == "__main__":
    main()
