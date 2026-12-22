# controllers/leagues_controller.py
from quart import Blueprint, request, jsonify
from services.league_service import LeagueService

class LeaguesController:
    def __init__(self, app, league_service:LeagueService):
        self.app = app
        self.league_service = league_service
        self.bp = Blueprint(name='leagues', import_name='leagues', url_prefix='/api/leagues')
        self.register_routes()
        self.app.register_blueprint(self.bp)

    def register_routes(self):
        @self.bp.route('/', methods=['GET'])
        async def get_leagues():
            leagues = await self.league_service.get_all()
            return jsonify({'leagues': leagues})

        @self.bp.route('/', methods=['POST'])
        async def create_league():
            data = await request.json or {}
            league = await self.league_service.create(data)
            return jsonify(league), 201

        @self.bp.route('/join', methods=['POST'])
        async def join_league():
            data = await request.json
            league_id = data.get('league_id')
            password = data.get('password')
            user_id = data.get('user_id')
            if not all([league_id, password, user_id]):
                return jsonify({'error': 'Missing fields'}), 400
            success = await LeagueService.join_league(league_id, password, user_id)
            if success:
                return jsonify({'message': 'Joined league'}), 200
            else:
                return jsonify({'error': 'Invalid credentials or already joined'}), 403
