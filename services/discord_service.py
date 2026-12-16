import os
import requests
from urllib.parse import urlencode

def get_discord_oauth_url():
    client_id = os.getenv('DISCORD_CLIENT_ID')
    redirect_uri = os.getenv('DISCORD_REDIRECT_URI', 'http://localhost:5000/api/auth/discord/callback')
    scope = 'identify'
    params = {
        'client_id': client_id,
        'redirect_uri': redirect_uri,
        'response_type': 'code',
        'scope': scope,
        'prompt': 'consent'
    }
    return f'https://discord.com/api/oauth2/authorize?{urlencode(params)}'

def exchange_code_for_token(code):
    client_id = os.getenv('DISCORD_CLIENT_ID')
    client_secret = os.getenv('DISCORD_CLIENT_SECRET')
    redirect_uri = os.getenv('DISCORD_REDIRECT_URI', 'http://localhost:5000/api/auth/discord/callback')
    url = 'https://discord.com/api/oauth2/token'
    data = {
        'client_id': client_id,
        'client_secret': client_secret,
        'grant_type': 'authorization_code',
        'code': code,
        'redirect_uri': redirect_uri
    }
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    resp = requests.post(url, data=data, headers=headers)
    if resp.status_code != 200:
        raise Exception(f'Discord token request failed: {resp.text}')
    return resp.json()
