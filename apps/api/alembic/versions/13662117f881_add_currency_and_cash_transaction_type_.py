"""add currency and cash transaction type enums

Revision ID: 13662117f881
Revises: 5fa860521bbc
Create Date: 2026-07-24 17:02:49.843722

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = '13662117f881'
down_revision: Union[str, Sequence[str], None] = '5fa860521bbc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

currency_enum = postgresql.ENUM(
    "CNY",
    "HKD",
    "USD",
    "SGD",
    "EUR",
    "GBP",
    "JPY",
    name="currency_enum",
    create_type=False,
)

cash_transaction_type_enum = postgresql.ENUM(
    "DEPOSIT",
    "WITHDRAWAL",
    "DIVIDEND",
    "INTEREST",
    "FEE",
    "TAX",
    "TRANSFER_IN",
    "TRANSFER_OUT",
    "OTHER",
    name="cash_transaction_type_enum",
    create_type=False,
)


def upgrade() -> None:
    bind = op.get_bind()

    # PostgreSQL enum types must exist before columns can use them.
    currency_enum.create(bind, checkfirst=True)
    cash_transaction_type_enum.create(bind, checkfirst=True)

    op.alter_column(
        "portfolios",
        "base_currency",
        existing_type=sa.String(length=3),
        type_=currency_enum,
        existing_nullable=False,
        postgresql_using="base_currency::text::currency_enum",
    )

    op.alter_column(
        "accounts",
        "currency",
        existing_type=sa.String(length=3),
        type_=currency_enum,
        existing_nullable=False,
        postgresql_using="currency::text::currency_enum",
    )

    op.alter_column(
        "securities",
        "currency",
        existing_type=sa.String(length=3),
        type_=currency_enum,
        existing_nullable=False,
        postgresql_using="currency::text::currency_enum",
    )

    op.alter_column(
        "trades",
        "currency",
        existing_type=sa.String(length=3),
        type_=currency_enum,
        existing_nullable=False,
        postgresql_using="currency::text::currency_enum",
    )

    op.alter_column(
        "cash_transactions",
        "currency",
        existing_type=sa.String(length=3),
        type_=currency_enum,
        existing_nullable=False,
        postgresql_using="currency::text::currency_enum",
    )

    op.alter_column(
        "cash_transactions",
        "transaction_type",
        existing_type=sa.String(length=30),
        type_=cash_transaction_type_enum,
        existing_nullable=False,
        postgresql_using=(
            "transaction_type::text::cash_transaction_type_enum"
        ),
    )


def downgrade() -> None:
    op.alter_column(
        "cash_transactions",
        "transaction_type",
        existing_type=cash_transaction_type_enum,
        type_=sa.String(length=30),
        existing_nullable=False,
        postgresql_using="transaction_type::text",
    )

    op.alter_column(
        "cash_transactions",
        "currency",
        existing_type=currency_enum,
        type_=sa.String(length=3),
        existing_nullable=False,
        postgresql_using="currency::text",
    )

    op.alter_column(
        "trades",
        "currency",
        existing_type=currency_enum,
        type_=sa.String(length=3),
        existing_nullable=False,
        postgresql_using="currency::text",
    )

    op.alter_column(
        "securities",
        "currency",
        existing_type=currency_enum,
        type_=sa.String(length=3),
        existing_nullable=False,
        postgresql_using="currency::text",
    )

    op.alter_column(
        "accounts",
        "currency",
        existing_type=currency_enum,
        type_=sa.String(length=3),
        existing_nullable=False,
        postgresql_using="currency::text",
    )

    op.alter_column(
        "portfolios",
        "base_currency",
        existing_type=currency_enum,
        type_=sa.String(length=3),
        existing_nullable=False,
        postgresql_using="base_currency::text",
    )

    bind = op.get_bind()

    cash_transaction_type_enum.drop(bind, checkfirst=True)
    currency_enum.drop(bind, checkfirst=True)
    # ### end Alembic commands ###
