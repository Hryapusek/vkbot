import os
import dotenv
import time
import typing

import vk_api

import constants
import vk.longpoll
import vk.messages
import handlers.handler

def create_api() -> vk_api.VkApi:
    token = os.environ["S0_VK_API_TOKEN"]
    api = vk_api.VkApi(token=token)
    return api

def is_my_message(user_id: int) -> bool:
    return user_id == constants.ME_ID

def is_message_bot_response(user_id: int, text: str) -> bool:
    if user_id != constants.ME_ID:
        return False

    if constants.BOT_PREFIX in text:
        return True

    return False


class Dispatcher:
    Function = typing.Callable[[vk_api.VkApi, dict], None]

    def __init__(self, api) -> None:
        self.api = api
        self.handlers: typing.List[__class__.Function] = []

    def register_handler(self, handler: Function) -> None:
        self.handlers.append(handler)

    def process_event(self, message) -> bool:
        """
        Return:
            bool: True if exit required, False otherwise
        """
        try:
            print(f"Received message: {message}")

            if is_my_message(message["from_id"]):
                print("Message from me, ignoring")
                return False

            if is_message_bot_response(message["from_id"], message["text"]):
                print("Response found, ignoring")
                return False

            for handler in self.handlers:
                handler(self.api, message)

        except Exception as e:
            print(f"An error occurred: {e}")

        return False

def main():
    dotenv.load_dotenv()

    api = create_api()
    longpoll = vk.longpoll.VkLongPoll(api)
    dispatcher = Dispatcher(api)
    dispatcher.register_handler(handlers.handler.default_reply)  # Example of registering a handler

    while True:
      for message in longpoll:
          if dispatcher.process_event(message):
              return

      print("Waiting for new events...")
      time.sleep(3)


if __name__ == "__main__":
    main()
