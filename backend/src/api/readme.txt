
To run normal the WSGI server, in the terminal use command:

python manage.py runserver

To run server the ASGI server with websockets, in the terminal use command:

daphne -b 0.0.0.0 -p 8000 main.asgi:application

To run the Vue, in terminal use command:

npm run dev