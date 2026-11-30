# RSA and an encrypted chat

Discrete Mathematics coursework, IMAT degree (ICAI – Universidad Pontificia Comillas), academic year 2026/2027. Authors: María Caballo Calderón and Lucas García Cucala (group GP23A).

An RSA cryptosystem written in Python, built on the modular-arithmetic library from the previous project: key generation, a padding scheme with random digits, encryption and decryption of integers and of strings character by character, and two attacks on RSA. It also includes an end-to-end encrypted chat ("criptochat") with a helper program to register users.

## What is in the repository

Everything is in the `Entrega/` folder:

| File | Contents |
|---|---|
| `modular.py` | Modular-arithmetic library from the previous project. |
| `rsa.py` | The RSA layer, built on `modular.py`: key generation, padding, encryption and decryption of integers and strings, and the two attacks. |
| `registrarusuario.py` | Helper program to register chat users. |
| `criptochat.py` | End-to-end encrypted chat. |
| `probar_x.py` | Runs the chosen-plaintext attack on the ciphertext in `X.txt`. |
| `X.txt` | Public key and ciphertext of user X. |
| `tests/` | `pytest` tests. |
| `pub_ejemplo.txt`, `priv_ejemplo.txt` | Example key files. |
| `P2GP23A.pdf` | Project report. |

## How RSA is implemented

- **Key generation.** RSA keys are generated from primes in a given interval.
- **Padding.** Random digits are added to the message before encryption.
- **Encryption and decryption.** Both work on integers and on strings, character by character.

## Attacks implemented

- **Breaking the private key** (`romper_clave`): recovers the private key by factorising `n`.
- **Chosen-plaintext attack** (`ataque_texto_elegido`): works on ciphertexts produced without padding. It was used to decrypt user X's ciphertext.

