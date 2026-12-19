from machine import Pin, I2C
import ssd1306
import time

# 1. Test I2C & OLED
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
devices = i2c.scan()
print("I2C addresses found:", [hex(d) for d in devices])

if not devices:
    print("ERROR: No I2C device found. Check VCC (3V3), GND, SDA (GP0), SCL (GP1).")
else:
    oled = ssd1306.SSD1306_I2C(128, 64, i2c)
    oled.fill(0)
    oled.text("Hardware Test", 10, 10)
    oled.text("OLED: OK", 10, 30)
    oled.show()
    print("OLED initialized successfully.")