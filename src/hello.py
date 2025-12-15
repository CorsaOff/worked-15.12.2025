$code = @'
#!/usr/bin/env python3
"""
HelloWorld - пример программы
"""

def main():
    """Основная функция"""
    greeting = "Hello, World!"
    print(f"🎉 {greeting}")
    
    # Демонстрация форматирования
    languages = ["Python", "JavaScript", "Go", "Rust"]
    for i, lang in enumerate(languages, 1):
        print(f"{i}. Любимый язык: **{lang}**")

if __name__ == "__main__":
    main()
'@
