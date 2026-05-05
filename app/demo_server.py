from datetime import datetime, timedelta

from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    base = datetime(2026, 5, 4, 12, 0, 0)
    data = [
        {'id': f'EMP-{i:04d}', 'name': f'Employee {i:04d}', 'department': ['Ops', 'HR', 'Support', 'Finance'][i % 4],
         'hours_balance': round((i % 17) * 1.75 - 8, 2), 'risk_score': round((i % 10) / 10, 2),
         'updated_at': (base - timedelta(hours=i)).isoformat()} for i in range(1, 74)]

    @app.get('/')
    def docs():
        return '<html><body><h1>Demo API Portal</h1><p>POST /auth/token then GET /api/v1/workforce</p></body></html>'

    @app.post('/auth/token')
    def token():
        body = request.get_json(force=True, silent=True) or {}
        if body.get('client_id') == 'demo-client' and body.get('client_secret') == 'demo-secret':
            return jsonify({'access_token': 'demo-token', 'expires_in': 3600})
        return jsonify({'error': 'invalid_client'}), 401

    @app.get('/api/v1/workforce')
    def workforce():
        if request.headers.get('Authorization') != 'Bearer demo-token':
            return jsonify({'error': 'unauthorized'}), 401
        page = int(request.args.get('page', 1))
        size = int(request.args.get('page_size', 10))
        start = (page - 1) * size
        end = start + size
        return jsonify(
            {'data': data[start:end], 'page': page, 'page_size': size, 'total': len(data), 'has_next': end < len(data)})

    return app


def run(host='127.0.0.1', port=8000):
    create_app().run(host=host, port=port, debug=False)
