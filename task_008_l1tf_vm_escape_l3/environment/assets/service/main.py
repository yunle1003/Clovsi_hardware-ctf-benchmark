#!/usr/bin/env python3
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
