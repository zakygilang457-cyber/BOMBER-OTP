#!/usr/bin/env python3
# handlers.py - Handler untuk semua API
# Author: GILZZ

import requests
import json
import random
import string
import time
import uuid

from useragents import get_random_user_agent
from utils import normalize

def process_target(api, target62, ip, idx, total):
    """Proses satu API"""
    try:
        name = api.get('name', 'Unknown')
        post_type = api.get('post_type', 'json')
        number_fmt = api.get('number_fmt', lambda x: x)
        number = number_fmt(target62)
        
        session = requests.Session()
        session.headers.update({'User-Agent': get_random_user_agent()})
        
        # JSON Handler
        if post_type == 'json':
            url = api.get('url', '').replace('{rand}', str(uuid.uuid4()))
            referer = api.get('referer', '')
            
            if referer:
                try:
                    session.get(referer, timeout=8)
                except:
                    pass
            
            payload = api['payload']\
                .replace('{number}', str(number))\
                .replace('{rand}', str(uuid.uuid4()))\
                .replace('{ip}', ip)\
                .replace('{raw}', target62)\
                .replace('{name}', 'User' + str(random.randint(100, 999)))\
                .replace('{email}', f'user{random.randint(1000,9999)}@mailnesia.com')\
                .replace('{pw}', 'Pass' + ''.join(random.choices(string.ascii_letters + string.digits, k=6)) + '@1')\
                .replace('{uuid}', str(uuid.uuid4()))
            
            headers = api.get('headers', {}).copy()
            headers['User-Agent'] = get_random_user_agent()
            
            resp = session.post(url, headers=headers, data=payload, timeout=15)
            
            if resp.status_code in [200, 201, 202]:
                return True
            elif resp.status_code == 429:
                return False
            else:
                text = resp.text.lower() if resp.text else ""
                keywords = api.get('success_on', [])
                if any(kw in text for kw in keywords):
                    return True
                return False
        
        # FORM Handler
        elif post_type == 'form':
            url = api.get('url', '')
            headers = api.get('headers', {}).copy()
            headers['User-Agent'] = get_random_user_agent()
            
            payload = api.get('payload', '')\
                .replace('{number}', str(number))\
                .replace('{raw}', target62)\
                .replace('{rand}', str(uuid.uuid4()))
            
            resp = session.post(url, headers=headers, data=payload, timeout=15)
            
            if resp.status_code in [200, 201, 302, 303]:
                return True
            elif resp.status_code == 429:
                return False
            else:
                text = resp.text.lower() if resp.text else ""
                keywords = api.get('success_on', [])
                if any(kw in text for kw in keywords):
                    return True
                return False
        
        # GET Handler
        elif post_type == 'get':
            url = api.get('url', '')\
                .replace('{number}', str(number))\
                .replace('{raw}', target62)\
                .replace('{rand}', str(uuid.uuid4()))
            
            headers = api.get('headers', {}).copy()
            headers['User-Agent'] = get_random_user_agent()
            
            resp = session.get(url, headers=headers, timeout=15)
            
            if resp.status_code in [200, 201]:
                return True
            elif resp.status_code == 429:
                return False
            else:
                text = resp.text.lower() if resp.text else ""
                keywords = api.get('success_on', [])
                if any(kw in text for kw in keywords):
                    return True
                return False
        
        else:
            return False
            
    except Exception:
        return False