import time
import RPi.GPIO as GPIO
import Adafruit_GPIO.SPI as SPI
import Adafruit_MCP3008 as MCP
#using physical pin 11 to blink an LED
GPIO.setmode(GPIO.BOARD)
chan_list = [11]
GPIO.setup(chan_list, GPIO.OUT)

# Hardware SPI configuration:
SPI_PORT   = 0
SPI_DEVICE = 0
mcp = MCP.MCP3008(spi=SPI.SpiDev(SPI_PORT, SPI_DEVICE))

# by taking readings and printing them out, find
# appropriate threshold levels and set them
# accordingly. Then, use them to determine
# when it is light or dark, quiet or loud.
lux_treshold= 200 # change this value
sound_treshold= 600# change this value


while True:
  time.sleep(0.5)
  pin = 11
  for i in range(5):
     time.sleep(0.5)
     GPIO.output(pin,GPIO.HIGH)
     time.sleep(0.5)
     GPIO.output(pin,GPIO.LOW)
  for i in range(50):
     time.sleep(0.1)
     value = mcp.read_adc(0)
     if(value > lux_treshold):
         print("bright")
     else:
         print("dark")
  for i in range(4):
     time.sleep(0.2)
     GPIO.output(pin,GPIO.HIGH)
     time.sleep(0.2)
     GPIO.output(pin,GPIO.LOW)
  for i in range(50):
     value = mcp.read_adc(1)
     if(value > sound_treshold):
        GPIO.output(pin,GPIO.HIGH)
        time.sleep(0.1)
        GPIO.output(pin,GPIO.LOW)
        print("sound "+str(value))
     else:
        time.sleep(0.1)
