from datetime import datetime

from sqlalchemy import BigInteger, String, Boolean, Text, DateTime, Integer, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base



class BaseModel(Base):
    __abtract__=True

    id:Mapped[int] = mapped_column(BigInteger, primary_key=True)
    create_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), default=func.now())
    update_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), default=func.now(), onupdate=func.now())

class User(BaseModel):
    __tablename__ = "user"

    emil:Mapped[str] = mapped_column(String(50), unique=True, nullable=True)
    password_hash:Mapped[str] = mapped_column(String(200), nullable=False)
    firs_name:Mapped[str] = mapped_column(String(20), nullable=False)
    last_name:Mapped[str] = mapped_column(String(20))
    profession_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("profession.id"), nullable=True)
    bio:Mapped[str] = mapped_column(Text)
    posts_count:Mapped[int] = mapped_column(BigInteger, default=0)
    posts_read_count:Mapped[int] = mapped_column(BigInteger)  
    is_active:Mapped[bool] = mapped_column(Boolean, default=True)
    is_superuser:Mapped[bool] = mapped_column(Boolean, default=False)
    is_staff:Mapped[bool] = mapped_column(Boolean, default=False)

    post:Mapped["Post"] = relationship("Post", backref="user")
    profession:Mapped["Profession"] = relationship("Profession", backref = "user")
    comment:Mapped["Comment"] = relationship("Comment", backref="user")


class Post(BaseModel):
    __tablename__ = "post"

    user_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("user.id"), primary_key=True)
    title:Mapped[str] = mapped_column(String(255))
    slug:Mapped[str] = mapped_column(String(100), unique=True)
    body:Mapped[str] = mapped_column(Text)
    category_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("category.id"), nullable=True)
    views_count:Mapped[int] = mapped_column(Integer, default=0)
    likes_count:Mapped[int] = mapped_column(Integer, default=0)
    comment_count:Mapped[int] = mapped_column(Integer, default=0)
    is_active:Mapped[bool] = mapped_column(Boolean, default=True)

    def __repr__(self):
        return {self.title}

    user:Mapped["User"] = relationship("User", backref="post")
    category:Mapped["Category"] = relationship("Category", backref="post")
    post_tag:Mapped["PostTag"] = relationship("PostTag", backref="post")
    post_media:Mapped["PostMedia"] = relationship("PostMedia", backref="post")

class Comment(BaseModel):
    __tablename__ = "comment"

    user_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("user.id"), nullable=False)
    text:Mapped[str] = mapped_column(Text, nullable=True)
    is_active:Mapped[bool] = mapped_column(Boolean)
    
    user:Mapped[list["User"]] = relationship("User", backref="comment")

class Profession(Base):
    __tablename__ = "profession"

    id:Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name:Mapped[str] = mapped_column(String(30))
    def __repr__(self):
        return {self.name}
    user = Mapped["User"] = relationship("User", backref="profession")

class PostTag(Base):
    __tablename__ = "post_tag"
    id:Mapped[int] = mapped_column(BigInteger, primary_key=True)
    post_id:Mapped[int] = mapped_column(BigInteger,ForeignKey("post.id"), primary_key=True)
    tag_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("tag.id"), primary_key=True)

    post:Mapped["Post"] = relationship("Post", backref="post_tag")
    tag:Mapped["Tag"] = relationship("Tag", backref="post_tag")

class Tag(Base):
    __tablename__ = "tag"

    id:Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name:Mapped[str] = mapped_column(String(30), nullable=False)
    slug:Mapped[str] = mapped_column(String(200), nullable=True)

    def __repr__(self):
        return f"Tag name:{self.name}"

    post_tag:Mapped["PostTag"] = relationship("PostTag", backref="tag")

class Media(Base):
    __tablename__ = "media"

    id:Mapped[str] = mapped_column(BigInteger, primary_key=True)
    url:Mapped[str] = mapped_column(String(100))
    def __repr__(self):
        return f"Media url:{self.url}"

    post_media:Mapped["PostMedia"] = relationship("PostMedia", backref="media")

class PostMedia(Base):
    __tablename__ = "post_media"

    id:Mapped[int] = mapped_column(BigInteger, primary_key=True)
    post_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("post.id"), primary_key=True)
    media_id:Mapped[int] = mapped_column(BigInteger, ForeignKey("media.id"), primary_key=True)

    def __repr__(self):
        return f"PostMedia({self.post_id}, {self.media_id})"

    post:Mapped["Post"] = relationship("Post", backref="post_media")
    media:Mapped["Media"] = relationship("Media", backref="post_media")

class Category(Base):
    __tablename__ = "category"

    id:Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name:Mapped[str] = mapped_column(String(30))
    slug:Mapped[str] = mapped_column(String(200))
    is_active:Mapped[bool] = mapped_column(Boolean, default=True)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), default=func.now())

    def __repr__(self):
        return f"Category;{self.name}"

    post:Mapped["Post"] = relationship("Post", backref="category")

