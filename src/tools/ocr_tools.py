from PIL import Image
import pytesseract

from src.utils.utils import register_tool

@register_tool(tags=["document_processing", "ocr"])
def extract_text_from_invoice(image_path: str) -> str:
    """
    从发票图片中读取文本内容。

    Args:
        image_path: 发票图片路径（jpg/png/pdf）

    Returns:
        提取的文本字符串
    """
    image = Image.open(image_path)

    # 可选优化：灰度 + 二值化
    # image = image.convert('L')  # 转灰度
    # image = image.point(lambda x: 0 if x<128 else 255)  # 简单二值化

    text = pytesseract.image_to_string(image, lang='chi_sim')  # explicitly use lang='chi_sim' for Chinese OCR
    return text
