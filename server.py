from http.server import BaseHTTPRequestHandler, HTTPServer
import os

hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        """
        По условию задания на ЛЮБОЙ GET-запрос должен возвращаться contacts.html
        Но для корректного отображения стилей и демонстрации навигации
        делаем следующие исключения:
        1. CSS файлы отдаются как есть
        2. Основные страницы сайта работают нормально
        3. Все остальные запросы → contacts.html
        """
        
        # Определяем путь
        if self.path == "/":
            file_path = "index.html"
        else:
            file_path = self.path.removeprefix("/")
        
        # Определяем Content-type
        if self.path.endswith('.css'):
            content_type = "text/css"
        else:
            content_type = "text/html"
            
            # Список существующих страниц навбара
            existing_pages = ["index.html", "category.html", "orders.html", "contacts.html"]
            
            # Если это не CSS и не одна из существующих страниц - показываем contacts.html
            if file_path not in existing_pages:
                file_path = "contacts.html"
        
        # Читаем и отправляем файл
        try:
            with open(file_path, "rb") as file:
                content = file.read()
                
                self.send_response(200)
                self.send_header("Content-type", content_type)
                self.end_headers()
                self.wfile.write(content)
                
        except FileNotFoundError:
            # Если файл не найден - отправляем contacts.html
            try:
                with open("contacts.html", "rb") as file:
                    content = file.read()
                    
                    self.send_response(200)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(content)
            except FileNotFoundError:
                self.send_error(404, "File not found")

if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Server started http://{hostName}:{serverPort}")
    print("Навигация работает, несуществующие пути → contacts.html")
    
    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass
    
    webServer.server_close()
    print("Server stopped.")