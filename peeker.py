#!/usr/bin/env python3

try:
    from termcolor import colored
except ImportError:
    print(f"\n[!] Falta la librería 'termcolor'.\nEjecuta: pip install -r requirements.txt")
    exit(1)

import argparse
import socket
import sys

def get_arguments():
    parser = argparse.ArgumentParser(description="Peeker: resuelve dominios a IP o IPs a dominios (reverse DNS)")
    parser.add_argument("--type", "-t", choices=["dominio", "ip"], required=True, dest="type",
        help="Especifica el tipo de resolucion (Ex: -t dominio o ip)"
        )
    parser.add_argument("--value", "-v", required=True, dest="value",
        help="Define el dominio o IP (Ex: -v 8.8.8.8 o google.com)"
        )
    args = parser.parse_args()
    return args.type, args.value

def dns_resolve(value):

    try:

        ip_address = socket.gethostbyname(value)
        print(colored(f"\n[+] La IP de {value} es: {ip_address}", 'green'))

    except socket.gaierror:
        print(colored(f"\n[-] Error: No se pudo resolver la IP", 'red'))
        sys.exit(1)

def reverse_dns(value):

    try:

        domain_name = socket.gethostbyaddr(value)
        print(colored(f"\n[+] El nombre del dominio de {value} es: {domain_name[0]}", 'green'))

    except (socket.gaierror, socket.herror):
        print(colored(f"\n[-] Error: No se pudo resolver el dominio", 'red'))
        sys.exit(1)

def main():

    type_arg, value = get_arguments()
    
    if type_arg == "dominio":
        dns_resolve(value)
    else:
        reverse_dns(value)

if __name__ == '__main__':
    main()
