import os
from google import genai
from google.genai import types

from PIL import Image
from io import BytesIO

# Example Functions
def add(num1: float, num2: float) -> float:
    """Add two numbers."""
    print(f"Tool Call: add(num1={num1}, num2={num2})")
    # TODO: Make API call
    return num1 + num2

def subtract(num1: float, num2: float) -> float:
    """Subtract second number from first number."""
    print(f"Tool Call: subtract(num1={num1}, num2={num2})")
    return num1 - num2

def multiply(num1: float, num2: float) -> float:
    """Multiply two numbers."""
    print(f"Tool Call: multiply(num1={num1}, num2={num2})")
    return num1 * num2

def divide(num1: float, num2: float) -> float:
    """Divide first number by second"""
    print(f"Tool Call: divide(num1={num1}, num2={num2})")
    return num1/num2

def largest(num1: float, num2: float ) -> float:
    """find largest number of 2 numbers"""
    print(f"Tool Call: largest(num1={num1}, num2={num2})")
    return num1 if num1> num2 else num2

def funcs():
    client = genai.Client()
    config = types.GenerateContentConfig(
        tools=[add, subtract, multiply, divide, largest]
    )

    prompt= input("Enter prompt to either add/subtract/multiply/divide/find largest of 2 numbers. do not divide by 0")
    # Make the request
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=config
    )

    # Print the final, user-facing response
    print(response.text)


def gen_image(prompt):
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=[prompt],
    )

    for part in response.candidates[0].content.parts:
        if part.text is not None:
            print(part.text)
        elif part.inline_data is not None:
            image = Image.open(BytesIO(part.inline_data.data))
            image.save("generated_image.png")
            image.show()

def desc_image(src):
    client = genai.Client()
    with open(src, 'rb') as f:
        image_bytes = f.read()

    client = genai.Client()
    response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=[
        types.Part.from_bytes(
        data=image_bytes,
        mime_type='image/jpeg',
        ),
        'Caption this image.'
    ]
    )

    print(response.text)


def main():
    image_gen = input("Describe an image to be generated: ")
    image_desc = input("Enter file path to describe image: ")

    gen_image(image_gen)
    desc_image(image_desc)

    funcs()
main()