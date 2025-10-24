# link do video: https://www.youtube.com/watch?v=5bpY8x53yuw


# server.py
import http.server
import socketserver

# Defina a porta em que o servidor vai rodar
PORT = 8000

# Define o diretório base (por padrão, o diretório atual)
Handler = http.server.SimpleHTTPRequestHandler

# Cria e inicia o servidor
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Servidor rodando em http://localhost:{PORT}")
    print("Pressione Ctrl+C para parar o servidor.")
    httpd.serve_forever()

    """
Instruções para rodar o servidor no codigo
    1. Abra o terminal integrado do VS Code.
    2. Execute no servidor bash: python server.py
    3. Abra o navegador e acesse: 👉 http://localhost:8000 ou http://127.0.0.1:8000/
    4. Para parar o servidor, volte ao terminal e pressione Ctrl + C.    
    """

# Para executar o servidor direto no terminal:
    # 1. Abra o terminal bash
    # 2. Navegue até o diretório do projeto.
    # 3. python -m http.server 8000
    # Abra o navegador e acesse: 👉 http://localhost:8000 ou http://127.0.0.1:8000/
