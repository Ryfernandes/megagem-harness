"""Public bot names for the CLI; add imports and __all__ entries for new bots."""

from bot_definitions.market_reader import MarketReader
from bot_definitions.small_bid_bot import SmallBidBot
from bot_definitions.ultimate_bot import UltimateBot

__all__ = [
    "MarketReader",
    "SmallBidBot",
    "UltimateBot",
]
