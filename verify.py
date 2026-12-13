import subprocess,json
from ctypes import CDLL,c_void_p,c_char_p
from PIL import Image
def decode(m):
    img=Image.new('L',(45,45),255)
    for y,row in enumerate(m):
        for x,v in enumerate(row):
            if v: img.putpixel((x+4,y+4),0)
    img=img.resize((450,450),0)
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
code=open('index.html').read().split('<script>')[1].split('const el=')[0]
for uri in ['tel:+12025550100','sms:+12025550100?body=S%C3%AD%20%26%20t%C3%BA','sms:+12025550100?body='+'A'*84]:
    m=json.loads(subprocess.check_output(['node','-e',code+'console.log(JSON.stringify(matrix('+json.dumps(uri)+')))']))
    assert decode(m)==uri
    print('OK',len(uri))
