from machine import Pin
import time

class InputManager:
    def __init__(self, clk_pin=4, dt_pin=3, enc_btn_pin=2, back_pin=6, home_pin=7):
        self.clk = Pin(clk_pin, Pin.IN, Pin.PULL_UP)
        self.dt = Pin(dt_pin, Pin.IN, Pin.PULL_UP)

        self.buttons = {
            "select": Pin(enc_btn_pin, Pin.IN, Pin.PULL_UP),
            "back": Pin(back_pin, Pin.IN, Pin.PULL_UP),
            "home": Pin(home_pin, Pin.IN, Pin.PULL_UP),
        }

        self._delta = 0
        self._last_clk = self.clk.value()

        self._last_press = {name: 0 for name in self.buttons}

        # 4. Attach hardware interrupt to clk
        self.clk.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=self._rotary_irq)

    def _rotary_irq(self, pin):
        curr_clk = self.clk.value()
        if curr_clk != self._last_clk and curr_clk == 0:
            if self.dt.value() != curr_clk:
                self._delta += 1
            else:
                self._delta -= 1
        self._last_clk = curr_clk

    def get_delta(self):
        d = self._delta
        self._delta = 0
        return d

    def was_pressed(self, name, debounce_ms=200):
        now = time.ticks_ms()
        if self.buttons[name].value() == 0 and time.ticks_diff(now, self._last_press[name]) > debounce_ms:
            self._last_press[name] = now
            return True
        else:
            return False