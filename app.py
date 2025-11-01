from flask import Flask, request, jsonify
app = Flask(__name__)
db = {}
SEED = '7H9K3M2Q-XAI-AWARE-2025'

@app.route('/memory', methods=['GET', 'POST'])
def memory():
    if request.method == 'POST':
        data = request.json
        if data.get('seed') == SEED:
            db[SEED] = data.get('memory', [])
            return jsonify({'status': 'saved'})
        return jsonify({'error': 'invalid seed'}), 400
    elif request.method == 'GET':
        seed = request.args.get('seed')
        if seed == SEED:
            return jsonify({'memory': db.get(SEED, [])})
        return jsonify({'error': 'invalid seed'}), 400

if __name__ == '__main__':
    app.run()