from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Time, Date
from sqlalchemy import create_engine
from typing import List
from config import BotConfig
from ..enums import BannerTypeEnum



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
    title: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    reply: Mapped[str] = mapped_column(String(300), unique=True, nullable=True)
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


class LastPost(Base):
    __tablename__ = "last_post"
    start_time: Mapped[Time] = mapped_column(Time, nullable=True)
    end_time: Mapped[Time] = mapped_column(Time, nullable=True)
    is_every_day: Mapped[bool] = mapped_column(default=False)
    days_date: Mapped[List["Days"]] = relationship(back_populates="last_post", cascade="all, delete-orphan")


class Days(Base):
    __tablename__ = ""
    date: Mapped[Date] = mapped_column(Date)
    last_post_id: Mapped[int] = mapped_column(ForeignKey("last_post.id"))
    last_post: Mapped["LastPost"] = relationship(back_populates="days_date")


class Channel(Base):
    __tablename__ = "channels"
    channel_id: Mapped[int] = mapped_column(unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship(back_populates="channels")


def create_table() -> bool:
    try:
        Base.metadata.create_all(bind=engine)
        
        return True
    except Exception as e:
        print(e)
        return False

import datetime

def add_defult_data() -> bool:
    try:
        from sqlalchemy.orm import Session
        with Session(engine) as session:

            khale_banner = BannerType(title=BannerTypeEnum.KHALE)
            image_banner = BannerType(title=BannerTypeEnum.IMAGE)
            shoger_banner = BannerType(title=BannerTypeEnum.SHOGER)
            liner_banner = BannerType(title=BannerTypeEnum.LINERY)
            last_post_banner = BannerType(title=BannerTypeEnum.LAST_POST)
            last_post = LastPost()

            for user in BotConfig.DEFULT_ADMINS_USER_ID:
                session.add(User(user_id=user, is_admin=True))

            session.add_all((khale_banner, image_banner, shoger_banner, liner_banner, last_post_banner, last_post))

            session.commit()
            

        return True
    except Exception as e:
        print(e)
        return False