__author__ = "butzel"
__version__ = 20260402
__license__ = "AGPLv3"


# 3x5 font
FONT = {
    'A': [0b010, 0b101, 0b111, 0b101, 0b101],
    'B': [0b110, 0b101, 0b110, 0b101, 0b110],
    'C': [0b011, 0b100, 0b100, 0b100, 0b011],
    'D': [0b110, 0b101, 0b101, 0b101, 0b110],
    'E': [0b111, 0b100, 0b110, 0b100, 0b111],
    'F': [0b111, 0b100, 0b110, 0b100, 0b100],
    'G': [0b011, 0b100, 0b101, 0b101, 0b011],
    'H': [0b101, 0b101, 0b111, 0b101, 0b101],
    'I': [0b111, 0b010, 0b010, 0b010, 0b111],
    'J': [0b001, 0b001, 0b001, 0b101, 0b010],
    'K': [0b101, 0b101, 0b110, 0b101, 0b101],
    'L': [0b100, 0b100, 0b100, 0b100, 0b111],
    'M': [0b101, 0b111, 0b111, 0b101, 0b101],
    'N': [0b101, 0b111, 0b111, 0b111, 0b101],
    'O': [0b010, 0b101, 0b101, 0b101, 0b010],
    'P': [0b110, 0b101, 0b110, 0b100, 0b100],
    'Q': [0b010, 0b101, 0b101, 0b111, 0b011],
    'R': [0b110, 0b101, 0b110, 0b101, 0b101],
    'S': [0b011, 0b100, 0b010, 0b001, 0b110],
    'T': [0b111, 0b010, 0b010, 0b010, 0b010],
    'U': [0b101, 0b101, 0b101, 0b101, 0b010],
    'V': [0b101, 0b101, 0b101, 0b010, 0b010],
    'W': [0b101, 0b101, 0b111, 0b111, 0b101],
    'X': [0b101, 0b101, 0b010, 0b101, 0b101],
    'Y': [0b101, 0b101, 0b010, 0b010, 0b010],
    'Z': [0b111, 0b001, 0b010, 0b100, 0b111],
    '0': [0b111, 0b101, 0b101, 0b101, 0b111],
    '1': [0b010, 0b110, 0b010, 0b010, 0b111],
    '2': [0b110, 0b001, 0b010, 0b100, 0b111],
    '3': [0b110, 0b001, 0b010, 0b001, 0b110],
    '4': [0b101, 0b101, 0b111, 0b001, 0b001],
    '5': [0b111, 0b100, 0b110, 0b001, 0b110],
    '6': [0b011, 0b100, 0b111, 0b101, 0b111],
    '7': [0b111, 0b001, 0b010, 0b010, 0b010],
    '8': [0b111, 0b101, 0b010, 0b101, 0b111],
    '9': [0b111, 0b101, 0b111, 0b001, 0b110],
    ' ': [0b000, 0b000, 0b000, 0b000, 0b000],
    '.': [0b000, 0b000, 0b000, 0b000, 0b010],
    '!': [0b010, 0b010, 0b010, 0b000, 0b010],
    '?': [0b110, 0b001, 0b010, 0b000, 0b010],
    '-': [0b000, 0b000, 0b111, 0b000, 0b000],
    ':': [0b000, 0b010, 0b000, 0b010, 0b000],
    '(': [0b001, 0b010, 0b010, 0b010, 0b001],
    ')': [0b100, 0b010, 0b010, 0b010, 0b100],
    '@': [0b011, 0b101, 0b111, 0b100, 0b011],
    '/': [0b001, 0b001, 0b010, 0b100, 0b100],
    'a': [0b000, 0b011, 0b101, 0b111, 0b000],
    'b': [0b100, 0b110, 0b101, 0b110, 0b000],
    'c': [0b000, 0b011, 0b100, 0b011, 0b000],
    'd': [0b001, 0b011, 0b101, 0b011, 0b000],
    'e': [0b010, 0b111, 0b100, 0b011, 0b000],
    'f': [0b001, 0b010, 0b111, 0b010, 0b010],
    'g': [0b000, 0b011, 0b101, 0b011, 0b110],
    'h': [0b100, 0b110, 0b101, 0b101, 0b000],
    'i': [0b010, 0b000, 0b010, 0b010, 0b000],
    'j': [0b010, 0b000, 0b010, 0b010, 0b100],
    'k': [0b100, 0b101, 0b110, 0b101, 0b000],
    'l': [0b110, 0b010, 0b010, 0b010, 0b000],
    'm': [0b000, 0b111, 0b111, 0b101, 0b000],
    'n': [0b000, 0b110, 0b101, 0b101, 0b000],
    'o': [0b000, 0b010, 0b101, 0b010, 0b000],
    'p': [0b000, 0b110, 0b101, 0b110, 0b100],
    'q': [0b000, 0b011, 0b101, 0b011, 0b001],
    'r': [0b000, 0b011, 0b100, 0b100, 0b000],
    's': [0b000, 0b011, 0b010, 0b110, 0b000],
    't': [0b010, 0b111, 0b010, 0b010, 0b001],
    'u': [0b000, 0b101, 0b101, 0b011, 0b000],
    'v': [0b000, 0b101, 0b101, 0b010, 0b000],
    'w': [0b000, 0b101, 0b111, 0b111, 0b000],
    'x': [0b000, 0b101, 0b010, 0b101, 0b000],
    'y': [0b000, 0b101, 0b011, 0b001, 0b110],
    'z': [0b000, 0b111, 0b010, 0b111, 0b000],
}

COLS = 9
ROWS = 5
CHAR_W = 3

def setPixel(x, y, color=(7, 7, 7), pin=16):
    """ Pixel mit Koordinaten setzen """
    pin = __import__("machine").Pin(pin)
    np = __import__("neopixel").NeoPixel(pin, 45)
    idx = xyToIndex(x, y)
    if idx >= 0:
        np[idx] = color
        np.write()

def write(text, color=(4, 4, 4), pin=16):
    """ Zeigt 2 Zeichen an """
    pin = __import__("machine").Pin(pin)
    np = __import__("neopixel").NeoPixel(pin, 45)
    bitmap = textToBitmap(text)
    renderColumn(np, bitmap, 0, color)


def marquee(text,  color=(4, 4, 4), delay=0.12, loops=1, pin=16):
    """ scroll einen Text...  """
    pin = __import__("machine").Pin(pin)
    np = __import__("neopixel").NeoPixel(pin, 45)
    bitmap = textToBitmap(text)
    totalWidth = len(bitmap) + COLS 

    for _ in range(loops):
        for offset in range(-COLS, len(bitmap)):
            renderColumn(np, bitmap, offset, color)
            __import__("time").sleep(delay)

    # Danach Display loeschen
    for i in range(len(np)):
        np[i] = (0, 0, 0)
    np.write()

def clear(clr=(0,0,0), pin=16):
    """ Clear Screen """
    pin = __import__("machine").Pin(pin)
    np = __import__("neopixel").NeoPixel(pin, 45)
    for i in range(len(np)):
        np[i] = clr
    np.write()

def heart(clr=(24,0,0), pin=16):
    """ Zeichne ein Herz fuer mich"""
    pin = __import__("machine").Pin(pin)
    np = __import__("neopixel").NeoPixel(pin, 45)
    for i in range(len(np)):
        np[0]=(0,0,0)
        np[4]=clr
        np[12]=clr
        np[13]=clr
        np[14]=clr
        np[20]=clr
        np[21]=clr
        np[22]=clr
        np[23]=clr
        np[24]=clr
        np[28]=clr
        np[29]=clr
        np[30]=clr
        np[32]=clr
        np[33]=clr
        np[34]=clr
        np[38]=clr
        np[42]=clr
        np[39]=clr
        np[41]=clr
        np[31]=clr
        np.write()

def xyToIndex(x, y):
    """
	Mappe Koordinaten (x, y) auf Position im Strang.
    """
    if x < 0 or x >= COLS or y < 0 or y >= ROWS:
        return -1
    if y % 2 == 0:
        return y * COLS + x
    else:
        return y * COLS + (COLS - 1 - x)


def textToBitmap(text):
    columns = []
    for ch in text:
        glyph = FONT.get(ch, FONT[' '])
        for cx in range(CHAR_W):
            col = 0
            for row in range(ROWS):
                bits = glyph[ROWS - 1 - row]
                if bits & (1 << (CHAR_W - 1 - cx)):
                    col |= (1 << row)
            columns.append(col)
        columns.append(0)  # 1 pixel zw. Buchstaben
    return columns


def renderColumn(np, bitmap, offset, color=(4, 4, 4)):
    for x in range(COLS):
        srcX = offset + x
        if 0 <= srcX < len(bitmap):
            colData = bitmap[srcX]
        else:
            colData = 0
        for y in range(ROWS):
            idx = xyToIndex(x, y)
            if idx >= 0:
                if colData & (1 << y):
                    np[idx] = color
                else:
                    np[idx] = (0, 0, 0)
    np.write()


