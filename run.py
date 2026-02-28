from app import create_app

app = create_app()
def handler(request, context):
    return app(request.environ, lambda *args: None)

if __name__ == '__main__': 
    app.run(debug=True)
