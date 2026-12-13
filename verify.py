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

if __name__ == "__main__":
    from pathlib import Path
    html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
    encoder = html.split("<script>")[1].split("const el=")[0]
    prefix = "sms:+12025550100?body="
    cases = ["tel:+12025550100", prefix + "S%C3%AD%20%26%20t%C3%BA",
             prefix + "%F0%9F%93%B1", prefix + "%23%3F%26%2B%0A"]
    cases.extend(prefix + "A" * n for n in range(107 - len(prefix)))
    checks = """
    const cases = JSON.parse(require('fs').readFileSync(0, 'utf8'))
    let rejected = false
    try { matrix('A'.repeat(107)) }
    catch (e) { rejected = e.message === 'capacity' }
    if (!rejected) throw Error('107-byte payload accepted')
    console.log(JSON.stringify(cases.map(matrix)))
    """
    output = subprocess.check_output(["node", "-e", encoder + checks],
                                     input=json.dumps(cases).encode())
    matrices = json.loads(output)
    assert len(matrices) == len(cases)
    for uri, grid in zip(cases, matrices):
        assert decode(grid) == uri, uri
    print(f"PASS: {len(cases)} QR round trips and overflow rejection")
