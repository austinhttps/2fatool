from src.generate_2fa import generate_totp

def main():
    secret_key = input("Enter your secret key: ")
    otp_code = generate_totp(secret_key)
    print(f"🔢 Your OTP Code: {otp_code}")

if __name__ == "__main__":
    main()