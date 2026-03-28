from handlers.main_handler import MainHandler
from handlers.register_handler import RegisterHandler
from handlers.login_handler import LoginHandler
from handlers.profile_handler import ProfileHandler, MyProfileHandler
from 

routes = [
    (r"/", MainHandler),
    (r"/register", RegisterHandler),
    (r"/login", LoginHandler),
    (r"/profile", ProfileHandler), 
    (r"/profile/([0-9]+)", ProfileHandler), 
    (r"/my-profile", MyProfileHandler),
]