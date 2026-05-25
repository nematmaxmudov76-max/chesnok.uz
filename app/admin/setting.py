from starlette_admin.contrib.sqla import Admin

from starlette_admin.contrib.sqla import Admin

from app.database import engine
from app.models import User
from app.admin.auth import JSONAuthProvider
from app.admin.view import (
    UserAdminView,
    CommentAdminView,
    PostAdminView,
    CategoryAdminView,
    TagAdminView,
    ProfessionAdminView,
    MediaAdminView,
)
from app.models import Comment, Post, Category, Tag, Profession, Media

admin = Admin(
    engine=engine,
    title="Chesnokdek admin",
    base_url="/admin",
    auth_provider=JSONAuthProvider(login_path="/login", logout_path="/logout"),
)


admin.add_view(UserAdminView(User, icon="fa fa-user"))
admin.add_view(CommentAdminView(Comment, icon="fa fa-comment"))
admin.add_view(PostAdminView(Post, icon="fa fa-file-alt"))
admin.add_view(CategoryAdminView(Category, icon="fa fa-folder"))
admin.add_view(TagAdminView(Tag, icon="fa fa-tags"))
admin.add_view(ProfessionAdminView(Profession, icon="fa fa-briefcase"))
admin.add_view(MediaAdminView(Media, icon="fa fa-image"))
