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

# {0: 'abstract', 1: 'algorithm', 2: 'aside_text', 3: 'chart', 4: 'content', 5: 'formula', 6: 'doc_title', 7: 'figure_title', 8: 'footer', 9: 'footer', 10: 'footnote', 11: 'formula_number', 12: 'header', 13: 'header', 14: 'image', 15: 'formula', 16: 'number', 17: 'paragraph_title', 18: 'reference', 19: 'reference_content', 20: 'seal', 21: 'table', 22: 'text', 23: 'text', 24: 'vision_footnote'}