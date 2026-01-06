import vk_api
import vk_api.longpoll
import os
import dotenv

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


def process_event(api, event) -> bool:
  """

  Return:
      bool: True if exit required, False otherwise
  """
    try:
        if event is None:
            return False
        if event.type == vk_api.longpoll.VkEventType.MESSAGE_NEW:
            if (
                event is None
                or event.user_id is None
                or event.text is None
            ):
                print("Received message with no user_id or text, ignoring")
                return False

            if is_message_bot_response(event.user_id, event.text):
                print("Message from me, ignoring")
                return False

            target_chat = event.peer_id

            print(f"Got message in chat {target_chat} from {event.user_id}")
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
      for event in longpoll:
          process_event(api, event)


if __name__ == "__main__":
    main()
