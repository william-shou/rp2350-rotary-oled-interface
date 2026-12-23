class DisplayUI:
    def __init__(self, oled):
        self.oled = oled

    def render(self, sm):
        self.oled.fill(0)

        if sm.state == "MAIN_MENU":
            self.oled.text("| MENU |", 16, 0)
            label = ""
            for i, item in enumerate(sm.menu_items):
                y = 16 + (i*14)

                if item == "LED Toggle":
                    if sm.led_on:
                        label = "LED: ON"
                    else:
                        label = "LED: OFF"
                else:
                    label = item

                if i == sm.selected_idx:
                    self.oled.fill_rect(0, y - 2, 128, 12, 1)
                    self.oled.text(f"> {label}", 4, y, 0)
                else:
                    self.oled.text(f"{label}", 4, y)

        elif sm.state == "EDIT_CONTRAST":
            self.oled.text("| Oled Contrast |", 16, 0)
            self.oled.text(f"Value: {sm.contrast}", 20, 22)

            bar_x, bar_y, bar_w, bar_h = 14, 36, 100, 10
            fill_w = int((sm.contrast / 255) * bar_w)
            self.oled.rect(bar_x, bar_y, bar_w, bar_h, 1)
            if fill_w > 0:
                self.oled.fill_rect(bar_x, bar_y, fill_w, bar_h, 1)

            self.oled.text("[Back] to exit", 8, 54)

        elif sm.state == "ABOUT":
            self.oled.text("| About |", 16, 0)
            self.oled.text("Pico 2 Control", 8, 12)
            self.oled.text("RP2350 UI v1.0", 8, 28)
            self.oled.text("[Back] to exit", 8, 54)

        self.oled.show()