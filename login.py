from db import supabase

EMAIL = "owner@demo.com"
PASSWORD = "owner"  # temp for local testing only

def login():
    res = supabase.auth.sign_in_with_password({
        "email": EMAIL,
        "password": PASSWORD
    })

    if not res.session:
        raise Exception("Login failed")

    print("\nACCESS TOKEN:\n")
    print(res.session.access_token)
    print("\nUSER ID:", res.user.id)

if __name__ == "__main__":
    login()
