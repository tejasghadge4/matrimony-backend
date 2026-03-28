import tornado.web
import tornado.escape

from models.user_model import get_user_by_email
from utils.hash import verify_password
from utils.auth import generate_token 

class LoginHandler(tornado.web.RequestHandler):
    def post(self):
        data = tornado.escape.json_decode(self.request.body)

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            self.set_status(400)
            return self.write({"error": "Email and password required"})

        user = get_user_by_email(email)

        if not user:
            self.set_status(404)
            return self.write({"error": "User not found"})

        if not verify_password(password, user[3]):
            self.set_status(401)
            return self.write({"error": "Invalid password"})

        token = generate_token(user[0])  

        self.write({
            "message": "Login successful",
            "token": token
        })