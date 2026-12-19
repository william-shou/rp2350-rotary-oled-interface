from machine import Pin, I2C
import ssd1306
import time

# 1. Test I2C & OLED
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=300000)
devices = i2c.scan()
print("I2C addresses found:", [hex(d) for d in devices])

if not devices:
    print("ERROR: No I2C device found. Check VCC (3V3), GND, SDA (GP0), SCL (GP1).")
else:
    time.sleep_ms(50)
    oled = ssd1306.SSD1306_I2C(128, 64, i2c)
    oled.fill(0)
    oled.text("Hardware Test", 10, 10)
    oled.text("OLED: OK", 10, 30)
    oled.show()
    print("OLED initialized successfully.")

# 2. Setup Encoder & Buttons
clk = Pin(4, Pin.IN, Pin.PULL_UP)
dt = Pin(3, Pin.IN, Pin.PULL_UP)
enc_sw = Pin(2, Pin.IN, Pin.PULL_UP)
btn_back = Pin(6, Pin.IN, Pin.PULL_UP)
btn_home = Pin(7, Pin.IN, Pin.PULL_UP)

last_clk = clk.value()
counter = 0

print("Turn the encoder or press any button to test...")

while True:
    # Check rotation
    curr_clk = clk.value()
    if curr_clk != last_clk and curr_clk == 0:
        if dt.value() != curr_clk:
            counter += 1
            print("Encoder CW  | count:", counter)
        else:
            counter -= 1
            print("Encoder CCW | count:", counter)
    last_clk = curr_clk

    # Check buttons (0 = pressed because of PULL_UP)
    if enc_sw.value() == 0:
        print("Pressed: Encoder Button (GP2)")
        time.sleep_ms(200)
    elif btn_back.value() == 0:
        print("Pressed: Back Button (GP6)")
        time.sleep_ms(200)
    elif btn_home.value() == 0:
        print("Pressed: Home Button (GP7)")
        time.sleep_ms(200)

    time.sleep_ms(2)
