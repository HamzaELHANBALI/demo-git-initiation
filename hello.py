def saluer(nom: str) -> str:
    # Cette fonction prend un nom en entrée et retourne un message de salutation.
    return f"Bonjour, ceci est un test! {nom}"

def build_message(name: str) -> str:
    clean_name = name.strip() or "etudiant"
    return f"Bonjour {clean_name}, bienvenue au CNAM !"


if __name__ == "__main__":
    print("Hello, World!")
    print("nouvelle fonctionnalite")
    print(saluer("CNAM"))
