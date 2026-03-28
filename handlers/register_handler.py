from utils.hash import hash_password   
from models.user_model import create_user
import tornado.web


class RegisterHandler(tornado.web.RequestHandler):
    def post(self):
        data = tornado.escape.json_decode(self.request.body)

        name = data.get("name")
        email = data.get("email")
        password = data.get("password")

        if not name or not email or not password:
            self.set_status(400)
            return self.write({"error": "All fields required"})

        hashed_password = hash_password(password)   

        success = create_user(name, email, hashed_password)

        if not success:
            self.set_status(400)
            return self.write({"error": "Email already exists"})

        self.write({"message": "User registered successfully"})