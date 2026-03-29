
import http.server
import socketserver
import webbrowser

# Porta do servidor
PORTA = 8080

# Abre o servidor na pasta atual
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORTA), Handler) as httpd:
    print(f"✅ Servidor rodando em: http://localhost:{PORTA}")
    print("Pressione CTRL+C para parar.")
    webbrowser.open(f"http://localhost:{PORTA}")  # Abre o navegador automaticamente
    httpd.serve_forever()