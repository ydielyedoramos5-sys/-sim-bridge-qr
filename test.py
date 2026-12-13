from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
from ctypes import CDLL, c_void_p, c_char_p
import base64

def decode(p):
    raw = p.locator('canvas').evaluate("c=>c.toDataURL().split(',')[1]")
    img = Image.open(BytesIO(base64.b64decode(raw))).convert('L')
    z = CDLL('libzbar.so.0')
    for name in ['image_create','image_scanner_create','image_first_symbol']:
        getattr(z,'zbar_'+name).restype=c_void_p
    z.zbar_symbol_get_data.restype=c_char_p
    im=c_void_p(z.zbar_image_create())
    sc=c_void_p(z.zbar_image_scanner_create())
    pixels=img.tobytes()
    z.zbar_image_set_format(im,int.from_bytes(b'Y800','little'))
    z.zbar_image_set_size(im,*img.size)
    z.zbar_image_set_data(im,pixels,len(pixels),None)
    assert z.zbar_scan_image(sc,im)>0
    result=z.zbar_symbol_get_data(c_void_p(z.zbar_image_first_symbol(im))).decode()
    z.zbar_image_destroy(im)
    z.zbar_image_scanner_destroy(sc)
    return result

with sync_playwright() as pw:
    b=pw.chromium.launch()
    p=b.new_page(viewport={'width':375,'height':800},offline=True)
    p.goto(Path('index.html').resolve().as_uri())
    p.fill('#phone','+1*23456789')
    assert p.is_hidden('canvas')
    p.fill('#phone','+1 (202) 555-0100')
    assert decode(p)=='tel:+12025550100'
    p.click('#sms')
    p.fill('#bodyText','Sí & tú')
    assert decode(p)=='sms:+12025550100?body=S%C3%AD%20%26%20t%C3%BA'
    p.fill('#bodyText','A'*84)
    assert len(decode(p))==106
    p.fill('#bodyText','A'*85)
    assert p.is_hidden('canvas') and not p.get_attribute('#open','href')
    p.click('#reset')
    assert not p.input_value('#phone') and not p.input_value('#bodyText')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    p.click("#lang")
    assert p.locator("html").get_attribute("lang")=="en"
    p.click("#demo")
    assert decode(p)=="sms:+12025550100?body=S%C3%AD%20%26%20t%C3%BA"
    p.click("#lang")
    assert p.input_value("#bodyText")=="Sí & tú"
    p.click("#call")
    assert decode(p)=="tel:+12025550100"
    p.click("#reset")
    assert p.is_hidden("canvas") and not p.get_attribute("#open","href")
    b.close()
    print('OK')

