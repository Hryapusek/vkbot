

def send_message(api, peer_id, message):
    api.method(
        "messages.send",
        {
            "peer_id": peer_id,
            "message": message,
            "random_id": 0,
        },
    )