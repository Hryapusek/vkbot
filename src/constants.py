
BOT_PREFIX = "response:"
NADYA_ID = 435741144
ME_ID = 175640282

def prefix(message: str) -> str:
    return f"{BOT_PREFIX}\n{message}"