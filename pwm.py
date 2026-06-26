import random
import string

def generate_password(length):
    if length > 50:
        raise ValueError("Panjang password tidak boleh lebih dari 50 karakter")
    
    # Set karakter yang akan digunakan dalam password
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate password acak
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

def save_password_to_file(password, filename="password.txt"):
    with open(filename, 'w') as file:
        file.write(password)

def main():
    try:
        length = int(input("Masukkan panjang password yang diinginkan (maks 50 karakter): "))
        password = generate_password(length)
        print("Password Anda: ", password)
        
        save_option = input("Apakah Anda ingin menyimpan password ini ke file? (ya/tidak): ").strip().lower()
        if save_option == 'ya':
            save_password_to_file(password)
            print("Password telah disimpan dalam file 'password.txt'.")
        else:
            print("Password tidak disimpan.")
    except ValueError as e:
        print("Error:", e)
    except Exception as e:
        print("Terjadi kesalahan:", e)

if __name__ == "__main__":
    main()
