from paddleocr import PaddleOCR

ocr = PaddleOCR(
    use_angle_cls=True,
    lang='en',
    show_log=False
)

def run_ocr(image):
    result = ocr.ocr(image)
    texts = []

    for line in result:
        for box, (text, conf) in line:
            texts.append({
                "text": text,
                "confidence": conf,
                "box": box
            })

    return texts
