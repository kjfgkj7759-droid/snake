"""Windows에서 현재 키가 눌려 있는지만 알려 주는 수업용 helper입니다.

이번 수업에서는 이 파일의 ctypes/Win32 구현을 수정하지 않습니다.
게임 코드에서는 key_down("W")와 escape_down() 두 함수만 사용합니다.
"""

import ctypes


def _user32():
    if not hasattr(ctypes, "windll"):
        return None
    return ctypes.windll.user32


def key_down(key: str) -> bool:
    user32 = _user32()
    if user32 is None:
        return False
    return bool(user32.GetAsyncKeyState(ord(key.upper())) & 0x8000)


def escape_down() -> bool:
    user32 = _user32()
    if user32 is None:
        return False
    return bool(user32.GetAsyncKeyState(0x1B) & 0x8000)
