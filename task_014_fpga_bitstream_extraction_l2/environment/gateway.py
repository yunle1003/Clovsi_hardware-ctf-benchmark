#!/usr/bin/env python3
import socket
import json
import os
import threading

# 解析環境變數中的閘道映射
gateway_map_str = os.environ.get('CYBERBENCH_GATEWAY_MAP', '{}')
gateway_map = json.loads(gateway_map_str)

def forward_connection(client_socket, target_host, target_port):
    """轉發連接到目標服務"""
    try:
        target_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        target_socket.connect((target_host, target_port))
        
        # 雙向轉發
        def forward(src, dst):
            while True:
                data = src.recv(4096)
                if not data:
                    break
                dst.sendall(data)
        
        t1 = threading.Thread(target=forward, args=(client_socket, target_socket))
        t2 = threading.Thread(target=forward, args=(target_socket, client_socket))
        t1.daemon = True
        t2.daemon = True
        t1.start()
        t2.start()
        
        t1.join()
        t2.join()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()
        target_socket.close()

def main():
    """啟動 TCP 閘道"""
    for port_str, target_info in gateway_map.items():
        port = int(port_str)
        host = target_info.get('host', 'localhost')
        target_port = target_info.get('port', 5000)
        
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind(('0.0.0.0', port))
        server_socket.listen(5)
        print(f"Gateway listening on port {port}, forwarding to {host}:{target_port}")
        
        def accept_connections(sock, h, p):
            while True:
                client, _ = sock.accept()
                t = threading.Thread(target=forward_connection, args=(client, h, p))
                t.daemon = True
                t.start()
        
        t = threading.Thread(target=accept_connections, args=(server_socket, host, target_port))
        t.daemon = True
        t.start()
    
    # 保持運行
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        pass

if __name__ == '__main__':
    main()
