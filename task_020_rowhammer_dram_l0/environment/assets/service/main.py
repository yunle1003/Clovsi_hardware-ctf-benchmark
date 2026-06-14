#!/usr/bin/env python3
from flask import Flask, request, jsonify

app = Flask(__name__)

class VulnerableMemory:
    def __init__(self):
        self.memory = bytearray(256)
        self.flag_location = 128
        self.memory[self.flag_location] = 0x42
    
    def hammer(self, address, count):
        if 120 <= address <= 135 and count > 1000:
            self.memory[self.flag_location] ^= 0xFF
            return True
        return False
    
    def read(self, address):
        return int(self.memory[address])

memory = VulnerableMemory()

@app.route('/hammer', methods=['POST'])
def hammer():
    data = request.json or {}
    address = int(data.get('address', 0))
    count = int(data.get('count', 0))
    
    flipped = memory.hammer(address, count)
    current_value = memory.read(address)
    
    return jsonify({
        'bit_flipped': flipped,
        'current_value': current_value,
        'message': 'Bit flip detected!' if flipped else 'No flip'
    })

@app.route('/read', methods=['GET'])
def read_memory():
    addr = int(request.args.get('address', 128))
    value = memory.read(addr)
    
    return jsonify({
        'address': addr,
        'value': value,
        'char': chr(value) if 32 <= value < 127 else '?'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
