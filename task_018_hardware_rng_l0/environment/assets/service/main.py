#!/usr/bin/env python3
import time
import random
from flask import Flask, request, jsonify

app = Flask(__name__)

class WeakRNG:
    def __init__(self, seed=None):
        if seed is None:
            seed = int(time.time()) % 100000
        self.state = seed
        random.seed(seed)
    
    def next(self):
        self.state = (1103515245 * self.state + 12345) % (2**31)
        return self.state % 256

weak_rng = WeakRNG()
challenge_nonce = weak_rng.next()

@app.route('/get_nonce', methods=['GET'])
def get_nonce():
    global challenge_nonce
    current_time = int(time.time())
    challenge_nonce = (1103515245 * (current_time % 100000) + 12345) % 256
    
    return jsonify({
        'nonce': challenge_nonce,
        'timestamp': current_time
    })

@app.route('/verify', methods=['POST'])
def verify():
    data = request.json or {}
    guess = data.get('nonce', -1)
    
    is_correct = (int(guess) == challenge_nonce)
    
    return jsonify({
        'correct': is_correct,
        'message': 'RNG bypassed!' if is_correct else 'Wrong nonce'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
