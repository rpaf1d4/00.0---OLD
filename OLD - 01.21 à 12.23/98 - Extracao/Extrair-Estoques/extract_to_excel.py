import os
import pandas as pd
from PIL import Image
import pytesseract

def extract_text_from_image(image_path):
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text

def parse_text_to_dataframe(text):
    # Process and parse the text to create a dataframe
    # This is a simplified example and should be customized based on the actual format of the text
    lines = text.split('\n')
    data = []
    for line in lines:
        if line.strip():  # Skip empty lines
            data.append(line.split())  # Split line into columns

    df = pd.DataFrame(data, columns=['COD', 'ITEM', 'QUANT', 'PALETE', 'SACARIA'])
    return df

def save_dataframe_to_excel(df, output_path):
    df.to_excel(output_path, index=False)

def main():
    input_folder = 'input_images'
    output_folder = 'output_excel'
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        if filename.endswith(('.png', '.jpg', '.jpeg')):
            image_path = os.path.join(input_folder, filename)
            text = extract_text_from_image(image_path)
            df = parse_text_to_dataframe(text)
            output_path = os.path.join(output_folder, f'{os.path.splitext(filename)[0]}.xlsx')
            save_dataframe_to_excel(df, output_path)
            print(f'Processed {filename}')

if __name__ == '__main__':
    main()
