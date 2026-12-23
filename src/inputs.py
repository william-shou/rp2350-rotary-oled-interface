from machine import Pin
import time


class InputManager:
    _TRANSITIONS = {
        (0b00, 0b01): -1, (0b01, 0b11): -1, (0b11, 0b10): -1, (0b10, 0b00): -1,
        (0b00, 0b10): +1, (0b10, 0b11): +1, (0b11, 0b01): +1, (0b01, 0b00): +1,
    }

    def __init__(self, clk_pin=4, dt_pin=3, enc_btn_pin=2, back_pin=6, home_pin=5):
        self.clk = Pin(clk_pin, Pin.IN, Pin.PULL_UP)
        self.dt = Pin(dt_pin, Pin.IN, Pin.PULL_UP)

        self.buttons = {
            "select": Pin(enc_btn_pin, Pin.IN, Pin.PULL_UP),
            "back": Pin(back_pin, Pin.IN, Pin.PULL_UP),
            "home": Pin(home_pin, Pin.IN, Pin.PULL_UP),
        }

        self._delta = 0
        self._raw_delta = 0
        self._state = (self.clk.value() << 1) | self.dt.value()
        self._last_press = {name: 0 for name in self.buttons}

        self.clk.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=self._rotary_irq)
        self.dt.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=self._rotary_irq)

    def _rotary_irq(self, pin):
        new_state = (self.clk.value() << 1) | self.dt.value()
        move = self._TRANSITIONS.get((self._state, new_state), 0)
        self._state = new_state

        if move != 0:
            self._raw_delta += move
            if new_state == 0b11:
                if self._raw_delta >= 2:
                    self._delta += 1
                elif self._raw_delta <= -2:
                    self._delta -= 1
                self._raw_delta = 0

    def get_delta(self):
        d = self._delta
        self._delta = 0
        return d

    def was_pressed(self, name, debounce_ms=200):
        now = time.ticks_ms()
        if self.buttons[name].value() == 0 and time.ticks_diff(now, self._last_press[name]) > debounce_ms:
            self._last_press[name] = now
            return True
        return False
