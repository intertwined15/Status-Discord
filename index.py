import asyncio
import time
import discord  # pip install discord.py-self

ACCOUNTS = [
    {
        "token": "Token acc ",
        "application_id": "Id BOt ",
        "large_image": "Địa chỉ hình ảnh ",
        "name": "DISCORD",
    }
]


class SelfBot(discord.Client):
    def __init__(self, acc: dict, index: int):
        # Tắt check update để đỡ tốn RAM (giống bên JS)
        super().__init__()
        self.acc = acc
        self.index = index

    async def on_ready(self):
        print(f"đã log acc : {self.user}")
        try:
            await self._set_rpc()
        except Exception as e:
            print(f"Lỗi cấu hình RPC: {e}")

    async def _set_rpc(self):
        acc = self.acc

        # Payload activity y hệt cấu trúc bên discord.js-selfbot-v13
        activity = {
            "application_id": acc["application_id"],
            "name": acc["name"],
            "type": 0,  # 0 = PLAYING
            "details": "DISCORD",
            "state": "DISCORD",
            "timestamps": {"start": int(time.time() * 1000)},
            "assets": {
                "large_image": acc["large_image"],
                "large_text": "DISCORD",
            },
            "buttons": ["Server", "Zyo"],
            "metadata": {
                "button_urls": [
                    "DISCORD",
                    "DISCORD",
                ]
            },
        }

        payload = {
            "op": 3,  # PRESENCE_UPDATE
            "d": {
                "activities": [activity],
                "status": "online",
                "since": 0,
                "afk": False,
            },
        }

        # Gửi thẳng qua gateway, bỏ qua change_presence mặc định
        await self.ws.send_as_json(payload)
        print(f"test -> RPC đã hoạt động thành công cho {self.user.name}")


async def run_account(acc: dict, index: int):
    client = SelfBot(acc, index)
    try:
        await client.start(acc["token"])
    except Exception as e:
        print(f"sai token tại tài khoản số {index + 1}: {e}")


async def main():
    tasks = [
        asyncio.create_task(run_account(acc, i))
        for i, acc in enumerate(ACCOUNTS)
    ]
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
