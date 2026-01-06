import vk_api

class VkLongPoll:
  def __init__(self, api: vk_api.VkApi) -> None:
    self.api = api
    res = api.method("messages.getLongPollServer", {"lp_version": 3, "need_pts": 1})
    self.key = res["key"]
    self.ts = res["ts"]
    self.pts = res["pts"]
    self.server = res["server"]


  def __iter__(self):
    res = self.api.method("messages.getLongPollHistory", {"ts": self.ts, "pts": self.pts})
    print(f"LongPoll history response: {res}")
    self.pts = res["new_pts"]
    messages = res["messages"]["items"]

    def __gen():
      for message in messages:
        yield message
      
    return __gen()