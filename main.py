from transformers import AutoModelForObjectDetection
import os
from dotenv import load_dotenv

load_dotenv()
def main():
    model_path = os.getenv("MODEL_PATH")
    model = AutoModelForObjectDetection.from_pretrained(model_path)

    # label list 확인
    print(model.config.id2label)

if __name__ == "__main__":
    main()

# - abstract
# - algorithm
# - aside_text
# - chart
# - content
# - display_formula
# - doc_title
# - figure_title
# - footer
# - footer_image
# - footnote
# - formula_number
# - header
# - header_image
# - image
# - inline_formula
# - number
# - paragraph_title
# - reference
# - reference_content
# - seal
# - table
# - text
# - vertical_text
# - vision_footnote