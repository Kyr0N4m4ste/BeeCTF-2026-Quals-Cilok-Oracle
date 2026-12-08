# Cilok Oracle

The service encrypts:

```text
user_input || flag
```

with AES-ECB and returns the ciphertext as hex.

ECB encrypts equal plaintext blocks into equal ciphertext blocks. Because the user input is directly prepended to the flag, the flag can be recovered with a byte-at-a-time ECB oracle attack.

For a 16-byte block, send 15 bytes of padding to move the first flag byte into the last byte of the first block. Then brute-force the last byte locally until the first ciphertext block matches. Repeat with shorter padding as more bytes are recovered.
