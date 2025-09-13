import random
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/janken', methods=['POST'])
def janken():
    player_hand = request.json.get('player_hand')
    if not player_hand:
        return jsonify({'error': '手を選択してください。'}), 400

    hands = ['gu', 'choki', 'pa']
    computer_hand = random.choice(hands)

    if player_hand == computer_hand:
        result = 'draw'
    elif (player_hand == 'gu' and computer_hand == 'choki') or \
            (player_hand == 'choki' and computer_hand == 'pa') or \
            (player_hand == 'pa' and computer_hand == 'gu'):
        result = 'win'
    else:
        result = 'lose'

    return jsonify({
        'player_hand': player_hand,
        'computer_hand': computer_hand,
        'result': result
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
