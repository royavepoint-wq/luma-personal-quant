from enum import Enum

class Currency(str, Enum):
    CNY = "CNY"
    HKD = "HKD"
    USD = "USD"
    SGD = "SGD"
    EUR = "EUR"
    GBP = "GBP"
    JPY = "JPY"


class CashTransactionType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    DIVIDEND = "DIVIDEND"
    INTEREST = "INTEREST"
    FEE = "FEE"
    TAX = "TAX"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"
    OTHER = "OTHER"

class Market(str, Enum):
    CN = "CN"
    HK = "HK"
    US = "US"
    SG = "SG"
    OTHER = "OTHER"


class AssetType(str, Enum):
    STOCK = "STOCK"
    ETF = "ETF"
    FUND = "FUND"
    BOND = "BOND"
    CASH = "CASH"
    OTHER = "OTHER"


class TradeSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class ImportType(str, Enum):
    HOLDINGS_SCREENSHOT = "HOLDINGS_SCREENSHOT"
    TRADE_HISTORY_SCREENSHOT = "TRADE_HISTORY_SCREENSHOT"
    MANUAL_ENTRY = "MANUAL_ENTRY"


class ImportStatus(str, Enum):
    UPLOADED = "UPLOADED"
    EXTRACTED = "EXTRACTED"
    NEEDS_REVIEW = "NEEDS_REVIEW"
    CONFIRMED = "CONFIRMED"
    REJECTED = "REJECTED"
    FAILED = "FAILED"


class RecordSource(str, Enum):
    MANUAL = "MANUAL"
    SCREENSHOT = "SCREENSHOT"
    BROKER_IMPORT = "BROKER_IMPORT"