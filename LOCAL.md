# Local Run

## Run Local without Docker

Recommended pakai virtualenv biar dependency bersih:

```bash
cd Cilok-Oracle
python3 -m venv .venv
.venv/bin/python -m pip install pycryptodome
.venv/bin/python src/chall.py
```

Input service harus hex. Contoh kirim `AAAA`:

```text
1
41414141
```

## Run Local with Docker

From the service folder:

```bash
cd Cilok-Oracle/src
docker compose up --build
```

In another terminal:

```bash
nc 127.0.0.1 3254
```

## Manual Solve

The service encrypts:

```text
input || flag
```

using AES-ECB with 16-byte blocks. ECB is deterministic, so the same plaintext block produces the same ciphertext block.

Manual byte-at-a-time idea:

1. Send 15 bytes of padding, for example `A * 15`.
2. The first unknown flag byte is now at the end of block 0.
3. Save ciphertext block 0 as target.
4. Try `A * 15 + guessed_byte` for every candidate byte.
5. When ciphertext block 0 matches the target, the guessed byte is the first flag byte.
6. Repeat with 14 bytes of padding for the second byte, 13 for the third byte, and so on.
7. After crossing 16 bytes, compare the next ciphertext block.

Because input is hex encoded, `A * 15` is:

```text
1
414141414141414141414141414141
```

Example for brute-forcing the first byte manually:

```text
target query:
1
414141414141414141414141414141

guess B:
1
41414141414141414141414141414142
```

If the first ciphertext block matches, the first byte is `B`.

## Automatic Solve

Solve against the local Python process:

```bash
cd Cilok-Oracle
.venv/bin/python solver/solve.py process
```

Solve against the Docker/netcat service:

```bash
cd Cilok-Oracle
.venv/bin/python solver/solve.py 127.0.0.1 3254
```

## Files

Give this to participants:

```text
dist/chall.py
```

Do not give these to participants:

```text
src/flag.txt
solver/solve.py
LOCAL.md
README.md
challenge.yml
src/
```

For deployment/admin, use:

```text
challenge.yml
src/
```
