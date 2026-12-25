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
            try:
                user_id = request.args.get('user_id')
                if not user_id:
                    return jsonify({'error': 'Missing user_id'}), 400
                leagues = await self.league_service.get_all(user_id)
                return jsonify({'leagues': leagues})
            except Exception as e:
                return jsonify({'error': str(e)}), 500

        @self.bp.route('/', methods=['POST'])
        async def create_league():
            try:
                data = await request.json or {}
                league = await self.league_service.create(data)
                return jsonify(league), 201
            except Exception as e:
                return jsonify({'error': str(e)}), 500

        @self.bp.route('/join', methods=['POST'])
        async def join_league():
            try:
                data = await request.json
                league_id = data.get('league_id')
                password = data.get('password')
                user_id = data.get('user_id')
                if not all([league_id, password, user_id]):
                    return jsonify({'error': 'Missing fields'}), 400
                success = await self.league_service.join_league(league_id, password, user_id)
                if success:
                    return jsonify({'message': 'Joined league'}), 200
                else:
                    return jsonify({'error': 'Invalid credentials or already joined'}), 403
            except Exception as e:
                return jsonify({'error': str(e)}), 500

        @self.bp.route('/<int:league_id>', methods=['GET'])
        async def get_league(league_id: int):
            try:
                league = await self.league_service.get_by_id(league_id)
                if not league:
                    return jsonify({'error': 'League not found'}), 404
                return jsonify(league), 200
            except Exception as e:
                return jsonify({'error': str(e)}), 500

        @self.bp.route('/<int:league_id>', methods=['PUT'])
        async def update_league(league_id: int):
            try:
                data = await request.json or {}
                league = await self.league_service.update(league_id, data)
                if not league:
                    return jsonify({'error': 'League not found'}), 404
                return jsonify(league), 200
            except Exception as e:
                return jsonify({'error': str(e)}), 500

        @self.bp.route('/soft-delete', methods=['POST'])
        async def soft_delete_league():
            try:
                data = await request.json
                league_id = data.get('league_id')
                if not league_id:
                    return jsonify({'error': 'Missing league_id'}), 400
                success = await self.league_service.soft_delete(league_id)
                if success:
                    return jsonify({'message': 'League soft deleted successfully'}), 200
                else:
                    return jsonify({'error': 'Failed to delete league'}), 500
            except Exception as e:
                return jsonify({'error': str(e)}), 500
