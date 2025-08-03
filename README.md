# 🕵️ Peeker

**Peeker** es una herramienta de línea de comandos (CLI) escrita en Python que permite resolver dominios a direcciones IP (resolución directa) y direcciones IP a nombres de dominio (resolución inversa, reverse DNS).

---

## ⚙️ Requisitos

- Python 3.x
- Instalar dependencias con:

```bash
pip install -r requirements.txt
```

---

## 🧪 Uso

```bash
python3 peeker.py -t <tipo> -v <valor>
```
## 🔹 Argumentos
- -t, --type: Tipo de resolución (dominio o ip)
- -v, --value: Dominio o IP a resolver

---

## 📌 Ejemplos

```bash
python3 peeker.py -t dominio -v github.com
python3 peeker.py -t ip -v 8.8.8.8
```

---

## 🛠️ En desarrollo

- Soporte para múltiples IPs o dominios
- Lectura desde archivo
- Resultados exportables
- Resolución de IPv6

---

## 🧑‍💻 Autor

Desarrollado por [b4dr3flxz](https://github.com/b4dr3flxz)

Este proyecto fue creado de forma autodidacta como parte de mi aprendizaje en Python y redes.
