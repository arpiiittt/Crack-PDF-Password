import itertools
import PyPDF2
import time

def brute_force_attack(file_path, max_length):
    print("initialized brute force attack...".title())
    start_time = time.perf_counter()
    charset = '0123456789'  # Only numeric characters
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)

        for length in range(1, max_length + 1):
            for attempt in itertools.product(charset, repeat=length):
                password = ''.join(attempt)
                try:
                    if reader.decrypt(password):
                        print(f"Success! The password is: {password}")
                        end_time = time.perf_counter()
                        print(f"Time taken to crack PDF: {end_time - start_time:.5f}")
                        return password
                except Exception as e:
                    print(f"An error occurred: {e}")
                    continue
    print("Password not found.")
    return None

def dict_attack(pdf_path, passwd_path):
    print("initialized dictionary attack...".title())
    start_time = time.perf_counter()
    with open(passwd_path, "rt") as f:
        reader = PyPDF2.PdfReader(pdf_path)
        for try_password in f:
            try_password = try_password.strip()
            try:
                if reader.decrypt(try_password):
                    print(f"Password found: {try_password}")
                    end_time = time.perf_counter()
                    print(f"Time taken to crack PDF: {end_time - start_time:.5f}")
                    return try_password
            except Exception as e:
                print(f"Error cracking password.\n{e}")
                continue
    print("Password not found.")
    return None

# Example usage
file_path = "example.pdf"

ask = input("brute force (or) dictionary attack? b/d: ")
if ask.lower().startswith("b"):
    brute_force_attack(file_path, 6)
elif ask.lower().startswith("d"):
    dict_attack(file_path, "pwnd.txt")
else:
    print("Invalid option, exiting...")
    exit()
