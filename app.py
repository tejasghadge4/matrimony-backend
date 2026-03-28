import tornado.ioloop
import tornado.web
from routes import routes
from db.database import init_db  


def make_app():
    return tornado.web.Application(routes)


if __name__ == "__main__":
    init_db()   

    app = make_app()
    app.listen(8000)
    print("Server running on http://localhost:8000")
    tornado.ioloop.IOLoop.current().start()