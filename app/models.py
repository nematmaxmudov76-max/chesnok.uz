from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Column,
    String,
    Boolean,
    Table,
    Text,
    DateTime,
    Integer,
    ForeignKey,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class BaseModel(Base):
    __abstract__ = True

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )
    update_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )


class User(BaseModel):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(50), unique=True, nullable=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    first_name: Mapped[str] = mapped_column(String(20), nullable=True)
    last_name: Mapped[str] = mapped_column(String(20), nullable=True)
    profession_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("profession.id"), nullable=True
    )
    bio: Mapped[str] = mapped_column(Text, nullable=True)
    posts_count: Mapped[int] = mapped_column(BigInteger, default=0)
    posts_read_count: Mapped[int] = mapped_column(BigInteger, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False)
    is_staff: Mapped[bool] = mapped_column(Boolean, default=False)
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False)
    deleted_email: Mapped[str] = mapped_column(String(50), nullable=True)

    def __repr__(self):
        return f"User email:{self.email}"

    posts: Mapped[list["Post"]] = relationship("Post", back_populates="users")
    profession: Mapped["Profession"] = relationship(
        "Profession", back_populates="users"
    )
    comment: Mapped[list["Comment"]] = relationship("Comment", back_populates="users")
    users_session_tokens: Mapped[list["UserSessionToken"]] = relationship(
        "UserSessionToken", back_populates="users", lazy="raise_on_sql"
    )
    like: Mapped[list["Like"]] = relationship("Like", back_populates="users")


class UserSessionToken(BaseModel):
    __tablename__ = "users_session_token"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    users_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id"),
        nullable=False,  # Token qaysi foydalanuvchiga tegishli ekanligini belgilash
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=func.now(),
        nullable=False,  # Token yaratish vaqti
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,  # Tokenning amal qilish muddati
    )
    token: Mapped[str] = mapped_column(String(255), nullable=False)

    users: Mapped["User"] = relationship(back_populates="users_session_tokens")

    def __str__(self):
        return f"UserSessionToken(users_id={self.users_id}, token={self.token})"


class Post(BaseModel):
    __tablename__ = "post"

    users_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("users.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    category_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("category.id"), nullable=True
    )
    views_count: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    likes_count: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    comment_count: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    def __repr__(self):
        return f"Post title: {self.title}"

    users: Mapped["User"] = relationship("User", back_populates="posts")
    category: Mapped["Category"] = relationship("Category", back_populates="post")
    post_tag: Mapped[list["PostTag"]] = relationship(
        back_populates="post", lazy="raise_on_sql"
    )
    post_media: Mapped[list["PostMedia"]] = relationship(
        "PostMedia", back_populates="post"
    )
    like: Mapped[list["Like"]] = relationship("Like", back_populates="post")


class Comment(BaseModel):
    __tablename__ = "comment"

    users_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("users.id"), nullable=False
    )
    text: Mapped[str] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    def __repr__(self):
        return f"Comment id:{self.id}"

    users: Mapped["User"] = relationship("User", back_populates="comment")


class Profession(BaseModel):
    __tablename__ = "profession"

    name: Mapped[str] = mapped_column(String(30), nullable=False)

    def __repr__(self):
        return f"Profession name: {self.name}"

    users: Mapped[list["User"]] = relationship("User", back_populates="profession")


class PostTag(Base):
    __tablename__ = "post_tag"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    post_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("post.id"), primary_key=True
    )
    tag_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("tag.id"), primary_key=True
    )

    def __repr__(self):
        return f"PostTag({self.post_id}, {self.tag_id})"

    post: Mapped["Post"] = relationship("Post", back_populates="post_tag")
    tag: Mapped["Tag"] = relationship("Tag", back_populates="post_tag")


class Tag(BaseModel):
    __tablename__ = "tag"

    name: Mapped[str] = mapped_column(String(30), nullable=False)
    slug: Mapped[str] = mapped_column(String(200), nullable=False)

    def __repr__(self):
        return f"Tag name:{self.name}"

    post_tag: Mapped[list["PostTag"]] = relationship(
        back_populates="tag", lazy="raise_on_sql"
    )


class Media(BaseModel):
    __tablename__ = "media"

    url: Mapped[str] = mapped_column(String(100), nullable=False)

    def __repr__(self):
        return f"Media url:{self.url}"

    post_media: Mapped[list["PostMedia"]] = relationship(
        "PostMedia", back_populates="media"
    )


class PostMedia(Base):
    __tablename__ = "post_media"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    post_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("post.id"), primary_key=True
    )
    media_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("media.id"), primary_key=True
    )

    def __repr__(self):
        return f"PostMedia({self.post_id}, {self.media_id})"

    post: Mapped["Post"] = relationship("Post", back_populates="post_media")
    media: Mapped["Media"] = relationship("Media", back_populates="post_media")


class Category(BaseModel):
    __tablename__ = "category"

    name: Mapped[str] = mapped_column(String(30))
    slug: Mapped[str] = mapped_column(String(200), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    def __repr__(self):
        return f"Category;{self.name}"

    post: Mapped[list["Post"]] = relationship(
        "Post", back_populates="category", lazy="raise_on_sql"
    )


class User_Search(Base):
    __tablename__ = "users_search"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    term: Mapped[str] = mapped_column(String(50), nullable=True)
    count: Mapped[int] = mapped_column(Integer, default=0)

    def __repr__(self) -> str:
        return f"User Search({self.term})"


class Device(BaseModel):
    __tablename__ = "device"

    user_agent: Mapped[str] = mapped_column(String(255), nullable=False)
    last_active: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    def __repr__(self) -> str:
        return f"Device:{self.user_agent}"

    like: Mapped[list["Like"]] = relationship("Like", back_populates="device")


class Like(Base):
    __tablename__ = "like"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    users_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    post_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("post.id"))
    device_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("device.id"))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )

    def __repr__(self) -> str:
        return f"Likes;{self.id}"

    users: Mapped["User"] = relationship("User", back_populates="like")
    post: Mapped["Post"] = relationship("Post", back_populates="like")
    device: Mapped["Device"] = relationship("Device", back_populates="like")

post_tag_m2m_table = Table(
    "post_tag_m2m",
    Base.metadata,
    Column("post_id", BigInteger, ForeignKey("post.id"), primary_key=True),
    Column("tag_id", BigInteger, ForeignKey("tag.id"), primary_key=True),
)