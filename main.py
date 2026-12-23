from machine import Pin, SoftI2C
import ssd1306
import time

from src.inputs import InputManager
from src.state_machine import StateMachine
from src.ui import DisplayUI

i2c = SoftI2C(sda=Pin(0), scl=Pin(1), freq=100000)
time.sleep_ms(200)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
led = Pin("LED", Pin.OUT)

inputs = InputManager()
sm = StateMachine()
ui = DisplayUI(oled)

last_contrast = sm.contrast
oled.contrast(sm.contrast)
led.value(sm.led_on)
ui.render(sm)

while True:
    changed = False

    delta = inputs.get_delta()
    if delta != 0:
        sm.handle_rotate(delta)
        changed = True

    if inputs.was_pressed("select"):
        sm.handle_select()
        changed = True
    elif inputs.was_pressed("back"):
        sm.handle_back()
        changed = True
    elif inputs.was_pressed("home"):
        sm.handle_home()
        changed = True

    if changed:
        led.value(sm.led_on)
        if sm.contrast != last_contrast:
            oled.contrast(sm.contrast)
            last_contrast = sm.contrast
        ui.render(sm)

    time.sleep_ms(10)