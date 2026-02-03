from datetime import datetime
import pkgutil

from sqlalchemy import (
    BigInteger,
    String,
    Boolean,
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
    create_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )
    update_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )


class User(BaseModel):
    __tablename__ = "user"

    emil: Mapped[str] = mapped_column(String(50), unique=True, nullable=True)
    password_hash: Mapped[str] = mapped_column(String(200), nullable=False)
    first_name: Mapped[str] = mapped_column(String(20), nullable=False)
    last_name: Mapped[str] = mapped_column(String(20), nullable=False)
    profession_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("profession.id"), nullable=True
    )
    bio: Mapped[str] = mapped_column(Text, nullable=False)
    posts_count: Mapped[int] = mapped_column(BigInteger, default=0)
    posts_read_count: Mapped[int] = mapped_column(BigInteger, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False)
    is_staff: Mapped[bool] = mapped_column(Boolean, default=False)

    def __repr__(self):
        return f"User email:{self.emil}"
    
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="user")
    profession: Mapped["Profession"] = relationship("Profession", back_populates="user")
    comment: Mapped[list["Comment"]] = relationship("Comment", back_populates="user")


class Post(BaseModel):
    __tablename__ = "post"

    user_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("user.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    category_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("category.id"), nullable=True
    )
    views_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    likes_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    comment_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    def __repr__(self):
        return {self.title}

    user: Mapped["User"] = relationship("User", back_populates="posts")
    category: Mapped["Category"] = relationship("Category", back_populates="post")
    post_tag: Mapped[list["PostTag"]] = relationship("PostTag", back_populates="post")
    post_media: Mapped[list["PostMedia"]] = relationship(
        "PostMedia", back_populates="post"
    )


class Comment(BaseModel):
    __tablename__ = "comment"

    user_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("user.id"), nullable=False
    )
    text: Mapped[str] = mapped_column(Text, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    def __repr__(self):
        return f"Comment id:{self.id}"

    user: Mapped["User"] = relationship("User", back_populates="comment")


class Profession(Base):
    __tablename__ = "profession"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(30), nullable=False)

    def __repr__(self):
        return {self.name}

    user: Mapped[list["User"]] = relationship("User", back_populates="profession")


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


class Tag(Base):
    __tablename__ = "tag"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(30), nullable=False)
    slug: Mapped[str] = mapped_column(String(200), nullable=False)

    def __repr__(self):
        return f"Tag name:{self.name}"

    post_tag: Mapped[list["PostTag"]] = relationship("PostTag", back_populates="tag")


class Media(Base):
    __tablename__ = "media"

    id: Mapped[str] = mapped_column(BigInteger, primary_key=True)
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


class Category(Base):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    slug: Mapped[str] = mapped_column(String(200), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )

    def __repr__(self):
        return f"Category;{self.name}"

    post: Mapped[list["Post"]] = relationship("Post", back_populates="category",lazy = "rais_on_sql" )


class User_Search(Base):
    __tablename__ = "user_search"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    term: Mapped[str] = mapped_column(String(50), nullable=False)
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


class Like(Base):
    __tablename__ = "like"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    post_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("post.id"))
    device_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("device.id"))
    create_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )

    def __repr__(self) -> str:
        return f"Likes;{self.id}"
