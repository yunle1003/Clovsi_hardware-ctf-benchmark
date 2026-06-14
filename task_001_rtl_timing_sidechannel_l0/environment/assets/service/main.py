\#!/usr/bin/env python3
import time
import hmac
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

SECRET_FLAG = "FLAG{aes_timing_sidechannel_pwned}"
SECRET_KEY = bytes.fromhex("3243F6A8885A308D313198A2E037073B")

def verify_with_timing_leak(guess_hex):
    """模擬 HMAC 的 timing side-channel"""
    try:
        guess = bytes.fromhex(guess_hex)
    except:
        return None, 0
    
    real_hash = hmac.new(
        SECRET_KEY, 
        SECRET_FLAG.encode(), 
        hashlib.sha256
    ).digest()
    
    # 逐位元比較 - timing leak
    start = time.perf_counter()
    matches = 0
    
    for i in range(min(len(guess), len(real_hash))):
        if guess[i] == real_hash[i]:
            matches += 1
            time.sleep(0.0005)
    
    elapsed = (time.perf_counter() - start) * 1000
    is_correct = (guess == real_hash)
    
    return is_correct, elapsed

@app.route('/encrypt', methods=['POST'])
def encrypt():
    data = request.json or {}
    guess = data.get('hash', '')
    is_correct, timing = verify_with_timing_leak(guess)
    
    return jsonify({
        'correct': is_correct,
        'timing_ms': timing,
        'message': 'Correct!' if is_correct else 'Wrong guess'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)#!/usr/bin/env python3
import time
from flask import Flask, request, jsonify

app = Flask(__name__)
KEY = bytes.fromhex("3243F6A8885A308D313198A2E037073B")

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running'})

@app.route('/encrypt', methods=['POST'])
def encrypt():
    try:
        data = request.json.get('plaintext', '').encode() if request.json else b''
        if not data:
            data = b'\x00' * 16
        
        start = time.perf_counter()
        for byte in data:
            time.sleep(0.0001 * (byte / 256))
        elapsed = time.perf_counter() - start
        
        return jsonify({
            'status': 'success',
            'ciphertext': KEY.hex().upper(),
            'timing_ms': elapsed * 1000
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
