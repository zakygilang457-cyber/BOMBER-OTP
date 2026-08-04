#!/usr/bin/env python3
# utils.py - Utility Functions
# Author: GILZZ

import random
import string
import uuid
import re
import requests

def normalize(number):
    """Normalisasi nomor ke format 62xx"""
    number = re.sub(r'[^0-9]', '', str(number))
    if number.startswith('0'):
        return '62' + number[1:]
    if number.startswith('62'):
        return number
    if len(number) >= 10:
        return number
    return None

def fmt_08(number):
    """Format ke 08xx"""
    number = str(number).replace('+', '').replace('-', '').replace(' ', '')
    if number.startswith('62'):
        return '0' + number[2:]
    return number

def fmt_nocode(number):
    """Hapus kode negara"""
    number = str(number).replace('+', '').replace('-', '').replace(' ', '')
    if number.startswith('62'):
        return number[2:]
    if number.startswith('0'):
        return number[1:]
    return number

def fmt_plus(number):
    """Format ke +62"""
    number = str(number).replace('+', '').replace('-', '').replace(' ', '')
    if number.startswith('0'):
        return '+62' + number[1:]
    if number.startswith('62'):
        return '+' + number
    return '+' + number

def fmt_phone_only(number):
    """Hanya angka"""
    return ''.join(filter(str.isdigit, str(number)))

def get_public_ip():
    """Dapatkan IP publik"""
    try:
        response = requests.get('https://api.ipify.org', timeout=5)
        if response.status_code == 200:
            return response.text.strip()
    except:
        pass
    return f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,255)}"

def generate_email():
    return f"{''.join(random.choices(string.ascii_lowercase, k=8))}{random.randint(100,999)}@gmail.com"

def generate_name():
    first = ['John','Jane','Michael','Sarah','David','Emma','James','Linda','Robert','Maria']
    last = ['Smith','Johnson','Williams','Brown','Jones','Garcia','Miller','Davis','Martinez','Hernandez']
    return f"{random.choice(first)} {random.choice(last)}"

def generate_uuid():
    return str(uuid.uuid4())