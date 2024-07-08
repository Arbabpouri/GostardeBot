from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Time, Date
from jdatetime import datetime as jalali
from sqlalchemy import create_engine
from typing import List
from config.config import BotConfig
from modules.enums import BannerTypeEnum

import jdatetime



engine = create_engine("sqlite:///database.db", echo=False)

class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
   __tablename__ = "users"
   user_id: Mapped[int] = mapped_column(unique=True)
   is_admin: Mapped[bool] = mapped_column(default=False)
   channels: Mapped[List["Channel"]] = relationship(back_populates="user", cascade="all, delete-orphan")
   banners: Mapped[List["Banner"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class BannerType(Base):
    __tablename__ = "banners_type"
    title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    reply: Mapped[int] = mapped_column(nullable=True)
    banners: Mapped[List["Banner"]] = relationship(back_populates="banner_type", cascade="all, delete-orphan")
    reshots: Mapped[List["Reshot"]] = relationship(back_populates="banner_type", cascade="all, delete-orphan")


class Reshot(Base):
    __tablename__ = "reshots"
    time: Mapped[Time] = mapped_column(Time)
    banner_type_id: Mapped[int] = mapped_column(ForeignKey("banners_type.id"), nullable=False)
    banner_type: Mapped["BannerType"] = relationship(back_populates="reshots")


class Banner(Base):
    __tablename__ = "banners"
    banner_id: Mapped[int] = mapped_column(unique=True)
    banner_type_id: Mapped[int] = mapped_column(ForeignKey("banners_type.id"))
    banner_type: Mapped["BannerType"] = relationship(back_populates="banners")
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="banners")
    posts: Mapped[List["Post"]] = relationship(back_populates="banner", cascade="all, delete-orphan")


class LastPost(Base):
    __tablename__ = "last_post"
    start_time: Mapped[Time] = mapped_column(Time, nullable=True)
    end_time: Mapped[Time] = mapped_column(Time, nullable=True)
    is_every_day: Mapped[bool] = mapped_column(default=False)
    days_date: Mapped[List["Days"]] = relationship(back_populates="last_post", cascade="all, delete-orphan")


class Days(Base):
    __tablename__ = "days"
    date: Mapped[Date] = mapped_column(Date)
    last_post_id: Mapped[int] = mapped_column(ForeignKey("last_post.id"))
    last_post: Mapped["LastPost"] = relationship(back_populates="days_date")


class Channel(Base):
    __tablename__ = "channels"
    channel_id: Mapped[int] = mapped_column(unique=True)
    channel_name: Mapped[str] = mapped_column(String(300))
    channel_url: Mapped[str] = mapped_column(String(350))
    is_lock: Mapped[bool] = mapped_column(default=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="channels")
    posts: Mapped[List["Post"]] = relationship(back_populates="channel", cascade="all, delete-orphan")


class Post(Base):
    __tablename__ = "posts"
    post_id: Mapped[int]
    reply_id: Mapped[int] = mapped_column(nullable=True)
    send_time: Mapped[Time] = mapped_column(Time, default=jalali.now().time())
    channel_id: Mapped[int] = mapped_column(ForeignKey("channels.id"))
    channel: Mapped["Channel"] = relationship(back_populates="posts")
    banner_id: Mapped[int] = mapped_column(ForeignKey("banners.id"))
    banner: Mapped["Banner"] = relationship(back_populates="posts")

