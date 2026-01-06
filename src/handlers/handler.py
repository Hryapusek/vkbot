import constants
import vk.messages

def default_reply(api, message):
    target_chat = message["peer_id"]

    print(f"Got message in chat {target_chat} from {message['from_id']}")
    print(f"Sending little response")

    message_to_send = ""

    if message["from_id"] != constants.NADYA_ID:
      message_to_send = constants.prefix("Hello from bot!")
    else:
      message_to_send = constants.prefix("Прости моя королева, ты права")

    vk.messages.send_message(
        api,
        target_chat,
        message_to_send,
    )
