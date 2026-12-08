from pwn import *
import string

# Matikan log default pwntools biar outputnya bersih
context.log_level = 'error'

# Menjalankan chall.py secara lokal
io = process(['python3', 'chall.py'])

def encrypt(hex_data):
    # Tunggu menu muncul dan kirim pilihan 1
    io.sendlineafter(b"> ", b"1")
    # Tunggu prompt bumbu dan kirim hex data
    io.sendlineafter(b"bumbu (hex): ", hex_data.encode())
    
    # Tangkap ciphertext-nya
    io.recvuntil(b"cilok: ")
    res = io.recvline().strip().decode()
    return res

print("[*] Memulai serangan ECB Oracle...")

flag = ""
# Asumsi panjang flag maksimal 64 byte, sesuaikan kalau ternyata lebih panjang
for i in range(64):
    # Hitung padding (A) biar 1 byte dari flag tergeser ke ujung block
    pad_len = 15 - (len(flag) % 16)
    pad = b"A" * pad_len
    
    # Ambil target block
    target_cipher = encrypt(pad.hex())
    block_index = len(flag) // 16
    target_block = target_cipher[block_index*32 : (block_index+1)*32]
    
    found = False
    # Brute-force 1 karakter
    for char in string.printable:
        # Gabungin padding + flag yang udah ketemu + tebakan karakter
        test_payload = pad + flag.encode() + char.encode()
        test_cipher = encrypt(test_payload.hex())
        
        # Ambil block yang lagi kita tes
        test_block = test_cipher[block_index*32 : (block_index+1)*32]
        
        # Kalau block-nya cocok sama target, berarti tebakan karakternya bener
        if test_block == target_block:
            flag += char
            print(f"[+] Flag progress: {flag}")
            found = True
            break
            
    # Berhenti kalau udah nemu kurung tutup atau nggak ada karakter yang cocok
    if not found or char == '}':
        break

print(f"\n[+] Sukses! Final Flag: {flag}")
io.close()
