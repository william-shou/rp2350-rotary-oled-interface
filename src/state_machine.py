class StateMachine:
    def __init__(self):
        self.state = "MAIN_MENU"

        self.menu_items = ["Contrast", "LED Toggle", "About"]
        self.selected_idx = 0

        self.contrast = 128
        self.led_on = False

    def handle_rotate(self, delta):
        if self.state == "MAIN_MENU":
            self.selected_idx = (self.selected_idx + delta) % len(self.menu_items)
        elif self.state == "EDIT_CONTRAST":
            self.contrast = max(0, min(255, self.contrast + delta * 15))

    def handle_select(self):
        if self.state == "MAIN_MENU":
            if(self.menu_items[self.selected_idx] == "Contrast"):
                self.state = "EDIT_CONTRAST"
            elif(self.menu_items[self.selected_idx] == "LED Toggle"):
                self.led_on = not self.led_on
            elif(self.menu_items[self.selected_idx] == "About"):
                self.state = "ABOUT"

    def handle_back(self):
        self.state = "MAIN_MENU"

    def handle_home(self):
        self.state = "MAIN_MENU"
        self.selected_idx = 0