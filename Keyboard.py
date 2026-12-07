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

KEYS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
curr_keys = set()
prev_keys = set()

def reset_input():
    prev_keys.clear()
    curr_keys.clear()

def process_input():
    global curr_keys, prev_keys
    prev_keys = curr_keys
    curr_keys = set()
    for key in KEYS:
        if key_down(key):
            curr_keys.add(key)
    if escape_down():
        curr_keys.add('ESCAPE')

def key_pressed(key:str)-> bool:
    key = key.upper()
    if key not in prev_keys and key in curr_keys:
        return True
    return False

def key_held(key:str)-> bool:
    key = key.upper()
    if key in prev_keys and key in curr_keys:
        return True
    return False

def key_released(key:str)-> bool:
    key = key.upper()
    if key in prev_keys and key not in curr_keys:
        return True
    return False
