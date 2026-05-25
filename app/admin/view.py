from starlette_admin.contrib.sqla import ModelView


class UserAdminView(ModelView):
    fields = [
        "id",
        "email",
        "password_hash",
        "first_name",
        "last_name",
        "profession_id",
        "bio",
        "posts_count",
        "posts_read_count",
        "is_active",
        "is_staff",
        "is_superuser",
        "is_deleted",
        "deleted_email",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_list = [
        "password_hash",
        "bio",
        "posts_count",
        "posts_read_count",
        "is_deleted",
        "deleted_email",
    ]
    exclude_fields_from_detail = []
    exclude_fields_from_create = [
        "id",
        "created_at",
        "updated_at",
        "posts_count",
        "posts_read_count",
    ]
    exclude_fields_from_edit = ["id", "password_hash", "created_at", "updated_at"]


class CommentAdminView(ModelView):
    fields = [
        "id",
        "users_id",
        "text",
        "is_active",
        "is_deleted",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]


class PostAdminView(ModelView):
    fields = [
        "id",
        "users_id",
        "title",
        "slug",
        "views_count",
        "likes_count",
        "comment_count",
        "is_active",
        "is_deleted",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = [
        "id",
        "created_at",
        "updated_at",
        "views_count",
        "likes_count",
        "comment_count",
    ]


class CategoryAdminView(ModelView):
    fields = [
        "id",
        "name",
        "slug",
        "is_active",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]


class ProfessionAdminView(ModelView):
    fields = [
        "id",
        "name",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]


class TagAdminView(ModelView):
    fields = [
        "id",
        "name",
        "slug",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]


class MediaAdminView(ModelView):
    fields = [
        "id",
        "url",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]


class DeviceadminView(ModelView):
    fields = [
        "id",
        "user_agent",
        "last_active",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]


class LikeAdminView(ModelView):
    fields = [
        "id",
        "users_id",
        "post_id",
        "created_at",
        "update_at",
    ]
    exclude_fields_from_create = ["id", "created_at", "updated_at"]
