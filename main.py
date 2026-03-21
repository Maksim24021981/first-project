from dotenv import load_dotenv
import os

def print_author():
    # Загружаем переменные из .env файла
    load_dotenv(dotenv_path='C:\Users\Admin\my_project_Python\my_project_git\main.py')
    
    # Читаем значение переменной AUTHOR из окружения
    author = os.getenv('AUTHOR')
    print(f"Автор проекта: {author}")

print_author()
