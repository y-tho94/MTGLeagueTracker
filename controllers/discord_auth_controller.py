from flask import Blueprint, jsonify, request, redirect, session
import os
import requests
from services.discord_service import get_discord_oauth_url, exchange_code_for_token

bp = Blueprint('discord_auth', __name__, url_prefix='/api/auth/discord')

@bp.route('/login')
def login():
	# Redirect user to Discord OAuth URL
	return redirect(get_discord_oauth_url())

@bp.route('/token')
def get_token():
	# Return the Discord access token if available
	if 'discord_user' in session:
		return {
			'token': session['discord_user']['access_token'],
			'refresh_token': session['discord_user']['refresh_token'], 
			'expires_in': session['discord_user']['expires_in']
		}, 200
	return {'error': 'No valid token found'}, 401

@bp.route('/callback')
def callback():
	code = request.args.get('code')
	if not code:
		return 'Missing code', 400
	try:
		token_response = exchange_code_for_token(code)
		# Store minimal user info in session for demo purposes
		session['discord_user'] = {
			'access_token': token_response.get('access_token'),
			'token_type': token_response.get('token_type'),
			'expires_in': token_response.get('expires_in'),
			'refresh_token': token_response.get('refresh_token')
		}
	except Exception as e:
		return f'Error during OAuth: {e}', 500
	# After login, redirect to home page
	return redirect(os.getenv('REACT_APP_BASE_URL'))

@bp.route('/api/auth/refresh', methods=['POST'])
def refresh_token():
	data = request.json or {}
	refresh_token_value = data.get('refresh_token')
	if not refresh_token_value:
		return jsonify({'error': 'Missing refresh token'}), 400
	client_id = os.getenv('DISCORD_CLIENT_ID')
	client_secret = os.getenv('DISCORD_CLIENT_SECRET')
	payload = {
		'client_id': client_id,
		'client_secret': client_secret,
		'grant_type': 'refresh_token',
		'refresh_token': refresh_token_value,
		'redirect_uri': os.getenv('DISCORD_REDIRECT_URI'),
		'scope': 'identify email guilds'
	}
	r = requests.post('https://discord.com/api/oauth2/token', data=payload, headers={'Content-Type': 'application/x-www-form-urlencoded'})
	if r.status_code != 200:
		return jsonify({'error': 'Failed to refresh token'}), 400
	new_tokens = r.json()
	response = jsonify(new_tokens)
	# Set httpOnly cookie for access_token (simplified)
	response.set_cookie('access_token', new_tokens.get('access_token'), httponly=True, samesite='Lax')
	return response