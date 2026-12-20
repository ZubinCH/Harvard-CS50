

def main():
    email = input("What's your email address? ").strip().lower()

    if validate(email):
        print("Valid")
    else:
        print("Invalid")


# Validate simple emails
def validate(email: str) -> bool:
    accepted_symbols = ".-_"

    if email.count("@") != 1:
        return False
    
    username, domain = email.split("@")

    for char in username:
        if not char.isalnum() and not char in accepted_symbols:
            return False

    for char in domain:
        if not char.isalnum() and not char == ".":
            return False
    
    if (domain.endswith(tuple(accepted_symbols)) 
        or domain.startswith(tuple(accepted_symbols)) 
        or username.startswith(tuple(accepted_symbols)) 
        or username.endswith(tuple(accepted_symbols)) 
        or ".." in (username + domain) 
        or domain.count(".") < 1 
        or username is None
        or domain is None
        ):
        return False
    
    return True


if __name__ == "__main__":
    main()