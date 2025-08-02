import secrets
import string

def generate_bearer_token(length=32):
    """
    Generate a random Bearer token of specified length and output it to stdout.
    
    Args:
        length (int): Length of the token to generate. Default is 32 characters.
    """
    characters = string.ascii_letters + string.digits
    token = ''.join(secrets.choice(characters) for _ in range(length))
    print(f"Bearer {token}")
    return token

if __name__ == "__main__":
    generate_bearer_token()
