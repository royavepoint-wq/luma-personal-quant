from datetime import date, datetime
from decimal import Decimal
from typing import Any
from uuid import UUID, uuid4

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    JSON,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import Enum as SAEnum

from app.db.base import Base
from app.models.enums import (
    AssetType,
    ImportStatus,
    ImportType,
    Market,
    RecordSource,
    TradeSide,
    Currency,
    CashTransactionType
)


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class Portfolio(TimestampMixin, Base):
    __tablename__ = "portfolios"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    base_currency: Mapped[Currency] = mapped_column(
    SAEnum(
        Currency,
        name="currency_enum",
        native_enum=True,
        validate_strings=True,
    ),
    nullable=False,
    default=Currency.CNY,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    accounts: Mapped[list["Account"]] = relationship(
        back_populates="portfolio",
        cascade="all, delete-orphan",
    )


class Account(TimestampMixin, Base):
    __tablename__ = "accounts"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    portfolio_id: Mapped[UUID] = mapped_column(
        ForeignKey("portfolios.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    broker: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    account_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    market: Mapped[Market] = mapped_column(
        Enum(Market, name="market_enum"),
        nullable=False,
    )

    currency: Mapped[Currency] = mapped_column(
    SAEnum(
        Currency,
        name="currency_enum",
        native_enum=True,
        validate_strings=True,
    ),
    nullable=False,
    )   

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    portfolio: Mapped["Portfolio"] = relationship(
        back_populates="accounts",
    )

    trades: Mapped[list["Trade"]] = relationship(
        back_populates="account",
    )

    holding_snapshots: Mapped[list["HoldingSnapshot"]] = relationship(
        back_populates="account",
    )

    import_batches: Mapped[list["ImportBatch"]] = relationship(
        back_populates="account",
    )


class Security(TimestampMixin, Base):
    __tablename__ = "securities"

    __table_args__ = (
        UniqueConstraint(
            "symbol",
            "exchange",
            name="uq_security_symbol_exchange",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    symbol: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    exchange: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    asset_type: Mapped[AssetType] = mapped_column(
        Enum(AssetType, name="asset_type_enum"),
        nullable=False,
    )

    currency: Mapped[Currency] = mapped_column(
    SAEnum(
        Currency,
        name="currency_enum",
        native_enum=True,
        validate_strings=True,
    ),
    nullable=False,
    )

    trades: Mapped[list["Trade"]] = relationship(
        back_populates="security",
    )

    holding_snapshots: Mapped[list["HoldingSnapshot"]] = relationship(
        back_populates="security",
    )


class ImportBatch(TimestampMixin, Base):
    __tablename__ = "import_batches"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    account_id: Mapped[UUID] = mapped_column(
        ForeignKey("accounts.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    import_type: Mapped[ImportType] = mapped_column(
        Enum(ImportType, name="import_type_enum"),
        nullable=False,
    )

    original_filename: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    status: Mapped[ImportStatus] = mapped_column(
        Enum(ImportStatus, name="import_status_enum"),
        nullable=False,
        default=ImportStatus.UPLOADED,
    )

    raw_extraction: Mapped[dict[str, Any] | None] = mapped_column(
        JSON,
        nullable=True,
    )

    imported_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    confirmed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    account: Mapped["Account"] = relationship(
        back_populates="import_batches",
    )

    trades: Mapped[list["Trade"]] = relationship(
        back_populates="import_batch",
    )

    holding_snapshots: Mapped[list["HoldingSnapshot"]] = relationship(
        back_populates="import_batch",
    )


class Trade(TimestampMixin, Base):
    __tablename__ = "trades"

    __table_args__ = (
        Index(
            "ix_trades_account_trade_date",
            "account_id",
            "trade_date",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    account_id: Mapped[UUID] = mapped_column(
        ForeignKey("accounts.id", ondelete="CASCADE"),
        nullable=False,
    )

    security_id: Mapped[UUID] = mapped_column(
        ForeignKey("securities.id"),
        nullable=False,
    )

    import_batch_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("import_batches.id", ondelete="SET NULL"),
        nullable=True,
    )

    trade_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    side: Mapped[TradeSide] = mapped_column(
        Enum(TradeSide, name="trade_side_enum"),
        nullable=False,
    )

    quantity: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    fees: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
        default=Decimal("0"),
    )

    taxes: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
        default=Decimal("0"),
    )

    currency: Mapped[Currency] = mapped_column(
    SAEnum(
        Currency,
        name="currency_enum",
        native_enum=True,
        validate_strings=True,
    ),
    nullable=False,
    )
    source: Mapped[RecordSource] = mapped_column(
        Enum(RecordSource, name="record_source_enum"),
        nullable=False,
        default=RecordSource.MANUAL,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    account: Mapped["Account"] = relationship(
        back_populates="trades",
    )

    security: Mapped["Security"] = relationship(
        back_populates="trades",
    )

    import_batch: Mapped["ImportBatch | None"] = relationship(
        back_populates="trades",
    )


class HoldingSnapshot(TimestampMixin, Base):
    __tablename__ = "holding_snapshots"

    __table_args__ = (
        UniqueConstraint(
            "account_id",
            "security_id",
            "snapshot_date",
            name="uq_holding_snapshot",
        ),
        Index(
            "ix_holdings_account_snapshot_date",
            "account_id",
            "snapshot_date",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    account_id: Mapped[UUID] = mapped_column(
        ForeignKey("accounts.id", ondelete="CASCADE"),
        nullable=False,
    )

    security_id: Mapped[UUID] = mapped_column(
        ForeignKey("securities.id"),
        nullable=False,
    )

    import_batch_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("import_batches.id", ondelete="SET NULL"),
        nullable=True,
    )

    snapshot_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    quantity: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    average_cost: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    market_price: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    market_value: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    unrealized_pnl: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
        default=Decimal("0"),
    )

    source: Mapped[RecordSource] = mapped_column(
        Enum(RecordSource, name="holding_source_enum"),
        nullable=False,
        default=RecordSource.MANUAL,
    )

    account: Mapped["Account"] = relationship(
        back_populates="holding_snapshots",
    )

    security: Mapped["Security"] = relationship(
        back_populates="holding_snapshots",
    )

    import_batch: Mapped["ImportBatch | None"] = relationship(
        back_populates="holding_snapshots",
    )


class CashTransaction(TimestampMixin, Base):
    __tablename__ = "cash_transactions"

    __table_args__ = (
        Index(
            "ix_cash_transactions_account_date",
            "account_id",
            "transaction_date",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    account_id: Mapped[UUID] = mapped_column(
        ForeignKey("accounts.id", ondelete="CASCADE"),
        nullable=False,
    )

    transaction_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    transaction_type: Mapped[CashTransactionType] = mapped_column(
    SAEnum(
        CashTransactionType,
        name="cash_transaction_type_enum",
        native_enum=True,
        validate_strings=True,
    ),
    nullable=False,
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(20, 6),
        nullable=False,
    )

    currency: Mapped[Currency] = mapped_column(
    SAEnum(
        Currency,
        name="currency_enum",
        native_enum=True,
        validate_strings=True,
    ),
    nullable=False,
)

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )