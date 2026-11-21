# Práctica de Criptografía RSA — IMAT

Repositorio de la práctica de criptografía para la asignatura de Matemática Discreta en el Grado en Ingeniería Matemática e Inteligencia Artificial (IMAT), ICAI — Universidad Pontificia Comillas (Curso 2026/2027).

---

## 👥 Integrantes
* **Grupo:** GP23A
* **Autores:**
  * María Caballo Calderón
  * Lucas García Cucala

---

## 📌 Resumen del Proyecto

Implementación de un sistema de cifrado RSA en Python (`rsa.py`) apoyado en la librería de aritmética modular de la práctica anterior (`modular.py`), y de un chat cifrado extremo a extremo (`criptochat.py`) con su programa auxiliar de alta de usuarios (`registrarusuario.py`).

Entre sus funcionalidades principales se incluyen la generación de claves RSA a partir de primos en un intervalo dado, el esquema de padding con cifras aleatorias, el cifrado y descifrado de enteros y de cadenas carácter a carácter, y dos ataques: recuperación de la clave privada mediante factorización de `n` (`romper_clave`) y ataque de texto claro elegido sobre cifrados sin padding (`ataque_texto_elegido`), usado para descifrar el criptograma del usuario X.

La carpeta `Entrega` incluye además los tests de `pytest`, los ficheros de ejemplo de claves y la memoria en PDF (`P2GP23A.pdf`).

---
