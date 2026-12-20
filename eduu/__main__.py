# SPDX-License-Identifier: MIT
# Copyright (c) 2018-2026 Amano LLC

import asyncio
import logging
import platform
import sys

from oxigram import idle

from .bot import Eduu
from .database import database
from .utils import http

logging.basicConfig(
    level=logging.INFO,
    format="%(name)s.%(funcName)s | %(levelname)s | %(message)s",
    datefmt="[%X]",
)

# To avoid some annoying log
logging.getLogger("oxigram.client").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

try:
    import uvloop
except ImportError:
    uvloop = None
    if platform.system() != "Windows":
        logger.warning("uvloop is not installed and therefore will be disabled.")


async def main():
    eduu = Eduu()

    try:
        # start the bot
        await database.connect()
        await eduu.start()

        if "test" not in sys.argv:
            await idle()
    except KeyboardInterrupt:
        # exit gracefully
        logger.warning("Forced stop… Bye!")
    finally:
        # close https connections and the DB if open
        await eduu.stop()
        await http.close()
        if database.is_connected:
            await database.close()


if __name__ == "__main__":
    # start the bot, using uvloop when available
    if uvloop is not None:
        uvloop.run(main())
    else:
        asyncio.run(main())
