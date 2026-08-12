import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.extensions.media_keys import MediaKeys
from kmk.modules.encoder import EncoderHandler
macropad = KMKKeyboard()
macropad.colpins = (board.GP4, board.GP2, board.GP1)
macropad.rowpins = (board.GP6, board.GP7, board.GP0)
macropad.diode_orientation = DiodeOrientation.COL2ROW
encoder_handler = EncoderHandler()
macropad.modules.append(encoder_handler)
macropad.extensions.append(MediaKeys())
encoder_handler.pins = (
    (board.GP26, board.GP27, None, 3),
    (board.GP28, board.GP29, None, 3)
)
macropad.keymap = [
    [  # Layer 0
        KC.MUTE, KC.NO, KC.MUTE,
        KC.F13, KC.F14, KC.F15,
        KC.F16, KC.F17, KC.F18
    ]
]
encoder_handler.encoder_map = [
  
    [
        (KC.LCTRL(KC.MINS), KC.LCTRL(KC.EQUAL)),  
        (KC.BRID, KC.BRIU)  
    ],

]
if __name__ == '__main__':
    macropad.go()