import os
import dotenv
import time

import vk_api
import vk_api.longpoll

import constants
import vk.longpoll

def create_api() -> vk_api.VkApi:
    token = os.environ["S0_VK_API_TOKEN"]
    api = vk_api.VkApi(token=token)
    return api


def is_message_bot_response(user_id: int, text: str) -> bool:
    if user_id != 175640282:
        return False

    if constants.BOT_PREFIX in text:
        return True

    return False


def process_event(api, message) -> bool:
    """
    Return:
        bool: True if exit required, False otherwise
    """

    try:
        print(f"Received message: {message}")
        if is_message_bot_response(message["from_id"], message["text"]):
            print("Message from me, ignoring")
            return False

        target_chat = message["peer_id"]

        print(f"Got message in chat {target_chat} from {message['from_id']}")
        print(f"Sending little response")

        api.method(
            "messages.send",
            {
                "peer_id": target_chat,
                "message": f"{constants.BOT_PREFIX}\nHello from bot!",
                "random_id": 0,
            },
        )
    except Exception as e:
        print(f"An error occurred: {e}")

    return False

def main():
    dotenv.load_dotenv()
    api = create_api()
    longpoll = vk.longpoll.VkLongPoll(api)
    while True:
      for message in longpoll:
          if process_event(api, message):
              return
      print("Waiting for new events...")
      time.sleep(3)


if __name__ == "__main__":
    main()
