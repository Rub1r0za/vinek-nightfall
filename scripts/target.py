#!/usr/bin/env python3
"""Local target label. No network requests, shell commands or scans."""
import argparse
import ipaddress
import json
import os
from pathlib import Path
import re
import tempfile


def state_path():
    return Path(os.environ.get('XDG_STATE_HOME', Path.home()/'.local/state'))/'vinek-nightfall/target.json'


def validate(address, name=''):
    address = address.strip()
    try:
        address = str(ipaddress.ip_address(address))
    except ValueError:
        if re.fullmatch(r'[0-9.]+', address):
            raise ValueError('Dirección IP no válida') from None
        try:
            address = address.rstrip('.').encode('idna').decode('ascii').lower()
        except UnicodeError:
            raise ValueError('Dominio no válido') from None
        label = r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?'
        if len(address) > 253 or not re.fullmatch(label + r'(?:\.' + label + r')*', address):
            raise ValueError('Usa una IP o un dominio, sin URL, puerto ni comandos')
    name = name.strip()
    if len(name) > 48 or (name and not re.fullmatch(r'[\w .-]+', name)):
        raise ValueError('Nombre: hasta 48 letras, números, espacios, puntos o guiones')
    return {'address': address, 'name': name}


def read_target():
    try:
        data = json.loads(state_path().read_text())
        return validate(data['address'], data.get('name', ''))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}


def write_target(data):
    path = state_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.target-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as handle:
            json.dump(data, handle, ensure_ascii=False)
            handle.write('\n')
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def main(argv=None):
    p = argparse.ArgumentParser(prog='settarget', description='Etiqueta local del objetivo de laboratorio')
    p.add_argument('address', nargs='?', help='IPv4, IPv6 o dominio')
    p.add_argument('name', nargs='?', default='', help='Nombre opcional del laboratorio')
    flags = p.add_mutually_exclusive_group()
    for flag in ('clear', 'show', 'json', 'address', 'prompt'):
        flags.add_argument('--'+flag, dest='mode', action='store_const', const=flag)
    a = p.parse_args(argv)
    if a.address and a.mode:
        p.error('No combines una dirección con opciones de consulta o limpieza')
    if a.mode == 'clear':
        write_target({})
        print('Objetivo eliminado.')
        return 0
    if a.address:
        try:
            data = validate(a.address, a.name)
        except ValueError as exc:
            p.error(str(exc))
        write_target(data)
    else:
        data = read_target()
    label = data.get('address', '')
    if data.get('name'):
        label += ' · ' + data['name']
    if a.mode == 'json':
        print(json.dumps(data, ensure_ascii=False))
    elif a.mode == 'address':
        print(data.get('address', ''))
    elif a.mode == 'prompt':
        if label:
            print('󰓾 ' + label)
    else:
        print('Objetivo: ' + label if label else 'Sin objetivo seleccionado.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
