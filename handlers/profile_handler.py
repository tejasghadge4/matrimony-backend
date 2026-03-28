import tornado.web
from utils.auth import decode_token
from models.profile_model import create_profile
from models.profile_model import get_profiles
from models.profile_model import update_profile
from models.profile_model import delete_profile
import tornado.escape


class BaseHandler(tornado.web.RequestHandler):
    def prepare(self):
        token = self.request.headers.get("Authorization")

        if not token:
            self.set_status(401)
            self.finish({"error": "Token required"})
            return

        # ✅ Handle Bearer token
        if token.startswith("Bearer "):
            token = token.split(" ")[1]

        from utils.auth import decode_token
        data = decode_token(token)

        if not data:
            self.set_status(401)
            self.finish({"error": "Invalid or expired token"})
            return

        self.user = data


class ProfileHandler(BaseHandler):

    def post(self):
        data = tornado.escape.json_decode(self.request.body)

        create_profile(
            self.user["user_id"],
            data.get("age"),
            data.get("gender"),
            data.get("religion"),
            data.get("city"),
            data.get("bio")
        )

        self.write({"message": "Profile created"})

    def get(self, profile_id=None):
        if profile_id:
            from models.profile_model import get_profile_by_id

            profile = get_profile_by_id(profile_id)

            if not profile:
                self.set_status(404)
                return self.write({"error": "Profile not found"})

            return self.write({"profile": profile})

        filters = {
            "city": self.get_argument("city", None),
            "religion": self.get_argument("religion", None),
            "age_min": self.get_argument("age_min", None),
            "age_max": self.get_argument("age_max", None),
            "page": int(self.get_argument("page", 1)),  # 👈 important
        }

        data = get_profiles(filters)

        self.write({
            "page": filters["page"],
            "page_size": 5,
            "profiles": data
        })
        
    def put(self):
        data = tornado.escape.json_decode(self.request.body)

        update_profile(
            self.user["user_id"],
            data.get("age"),
            data.get("gender"),
            data.get("religion"),
            data.get("city"),
            data.get("bio")
        )

        self.write({"message": "Profile updated"})
        
    def delete(self):
        delete_profile(self.user["user_id"])
        self.write({"message": "Profile deleted"})
        
        
class MyProfileHandler(BaseHandler):
    def get(self):
        from models.profile_model import get_profile_by_user_id

        profile = get_profile_by_user_id(self.user["user_id"])

        if not profile:
            self.set_status(404)
            return self.write({"error": "Profile not found"})

        self.write({"profile": profile})