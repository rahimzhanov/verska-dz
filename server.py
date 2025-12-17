from http.server import BaseHTTPRequestHandler, HTTPServer
import os

hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        """ Обработчик ВСЕХ GET-запросов - ВСЕГДА возвращаем contacts.html """
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        
       ``
        try:
            with open("contacts.html", "r", encoding="utf-8") as file:
                html_content = file.read()
                self.wfile.write(bytes(html_content, "utf-8"))
        except FileNotFoundError:s
            self.wfile.write(bytes("<h1>Файл contacts.html не найден</h1>", "utf-8"))

if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Server started http://{hostName}:{serverPort}")
    print("На ЛЮБОЙ GET-запрос возвращается contacts.html")
    
    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass
    
    webServer.server_close()
    print("Server stopped.")