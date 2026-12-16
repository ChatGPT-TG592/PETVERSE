import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import (
    JSON,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from petverse_api.enums import BehaviorState, Mood, Personality, Species

if TYPE_CHECKING:
    from petverse_api.models.user import User


class Base(DeclarativeBase):
    pass


class Pet(Base):
    __tablename__ = "pets"
    __table_args__ = (
        Index("ix_pets_owner_id", "owner_id"),
        Index("ix_pets_species", "species"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    owner_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    name: Mapped[str] = mapped_column(String(64), nullable=False)
    species: Mapped[Species] = mapped_column(Enum(Species, native_enum=False), nullable=False)
    personality: Mapped[Personality] = mapped_column(
        Enum(Personality, native_enum=False), default=Personality.CURIOUS, nullable=False
    )
    mood: Mapped[Mood] = mapped_column(
        Enum(Mood, native_enum=False), default=Mood.CONTENT, nullable=False
    )
    behavior_state: Mapped[BehaviorState] = mapped_column(
        Enum(BehaviorState, native_enum=False), default=BehaviorState.IDLE, nullable=False
    )

    hunger: Mapped[int] = mapped_column(Integer, default=80, nullable=False)
    thirst: Mapped[int] = mapped_column(Integer, default=80, nullable=False)
    energy: Mapped[int] = mapped_column(Integer, default=80, nullable=False)
    happiness: Mapped[int] = mapped_column(Integer, default=80, nullable=False)
    cleanliness: Mapped[int] = mapped_column(Integer, default=80, nullable=False)
    stimulation: Mapped[int] = mapped_column(Integer, default=80, nullable=False)

    experience: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    level: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    last_interaction_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    last_needs_update_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    born_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    custom_data: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    owner: Mapped["User"] = relationship("User", back_populates="pets")
    memories: Mapped[list["Memory"]] = relationship(
        "Memory", back_populates="pet", cascade="all, delete-orphan", lazy="selectin"
    )
    interactions: Mapped[list["Interaction"]] = relationship(
        "Interaction", back_populates="pet", cascade="all, delete-orphan", lazy="selectin"
    )


class User(Base):
    __tablename__ = "users"
    __table_args__ = (UniqueConstraint("yunohost_uid", name="uq_users_yunohost_uid"),)

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    yunohost_uid: Mapped[str | None] = mapped_column(String(64), nullable=True, unique=True)
    username: Mapped[str] = mapped_column(String(64), nullable=False)
    display_name: Mapped[str | None] = mapped_column(String(128), nullable=True)
    email: Mapped[str | None] = mapped_column(String(256), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    is_admin: Mapped[bool] = mapped_column(default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    pets: Mapped[list["Pet"]] = relationship("Pet", back_populates="owner", cascade="all, delete-orphan")


class Memory(Base):
    __tablename__ = "memories"
    __table_args__ = (Index("ix_memories_pet_id", "pet_id"),)

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    pet_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("pets.id", ondelete="CASCADE"), nullable=False
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)
    memory_type: Mapped[str] = mapped_column(String(32), nullable=False)
    importance: Mapped[int] = mapped_column(Integer, default=5, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    pet: Mapped["Pet"] = relationship("Pet", back_populates="memories")


class Interaction(Base):
    __tablename__ = "interactions"
    __table_args__ = (Index("ix_interactions_pet_id", "pet_id"),)

    id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    pet_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("pets.id", ondelete="CASCADE"), nullable=False
    )
    action_type: Mapped[str] = mapped_column(String(32), nullable=False)
    user_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    pet_response: Mapped[str | None] = mapped_column(Text, nullable=True)
    needs_before: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    needs_after: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    pet: Mapped["Pet"] = relationship("Pet", back_populates="interactions")