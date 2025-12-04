from typing import Tuple
import aiohttp

from hoyoencryptor import HoyoEncryptor

API_BASE = "https://sg-public-api.hoyolab.com"
LOGIN_URL = "/account/ma-passport/api/webLoginByPassword"
DEFAULT_HEADERS = {
    "Host": "sg-public-api.hoyolab.com",
    "Origin": "https://account.hoyolab.com",
    "Pragma": "no-cache",
    "Referer": "https://account.hoyolab.com/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "x-rpc-age_gate": "true",
    "x-rpc-aigis_v4": "true",
    "x-rpc-app_id": "c9oqaq3s3gu8",
    "x-rpc-app_version": "",
    "x-rpc-client_type": "4",
    "x-rpc-device_fp": "00000000000",
    "x-rpc-device_id": "41078bf3-f59b-40c3-9bba-defdf0e31186",
    "x-rpc-device_model": "Chrome 142.0.0.0",
    "x-rpc-device_name": "Chrome",
    "x-rpc-device_os": "Windows 10 64-bit",
    "x-rpc-game_biz": "bbs_oversea",
    "x-rpc-language": "en-us",
    "x-rpc-lifecycle_id": "d6e7088b-ffd5-41ae-913b-d0483e012b11",
    "x-rpc-referrer": "https://www.hoyolab.com/home",
    "x-rpc-sdk_version": "2.46.0",
}
# I have no idea what this field does
TOKEN_TYPE = 6


async def login(email: str, password: str) -> Tuple[str, str]:
    session = aiohttp.ClientSession("https://sg-public-api.hoyolab.com")
    hoyo_encryptor = HoyoEncryptor()
    encrypted_email = hoyo_encryptor.encrypt(email.strip())
    encrypted_password = hoyo_encryptor.encrypt(password)
    res = await session.post(
        LOGIN_URL,
        headers=DEFAULT_HEADERS,
        json={
            "account": encrypted_email,
            "password": encrypted_password,
            "token_type": TOKEN_TYPE,
        },
    )
    res.raise_for_status()
    ltuid, ltoken = None, None

    cookies = res.cookies
    if cookies.get("ltuid_v2"):
        ltuid = cookies.get("ltuid_v2").value
    if cookies.get("ltoken_v2"):
        ltoken = cookies.get("ltoken_v2").value

    if not cookies.get("ltuid_v2") or not cookies.get("ltoken_v2"):
        raise ValueError(f"No ltuid or ltoken found: {res.status=}")

    await session.close()
    return ltuid, ltoken
