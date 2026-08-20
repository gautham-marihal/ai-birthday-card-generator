import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
import base64
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="AI Birthday Card Maker", layout="centered")

st.title("🎨 AI Birthday Card Maker")

st.markdown("Create a fun birthday card with an AI generated image"\
            "and you own custom birthday wish....")
import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
import base64
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="AI Birthday Card Maker", layout="centered")

st.title("🎨 AI Birthday Card Maker")

st.markdown("Create a fun birthday card with an AI generated image and your own custom birthday wish")

image_prompt = st.text_input("What should the card show?", placeholder="e.g. A cute bunny with balloons in park")

message = st.text_input("Your birthday message:", placeholder="e.g. Happy Birthday!!!")

if st.button("🎂 Generate my Card"):
    if not image_prompt.strip() or not message.strip():
        st.warning("Please enter both a card message and image description")
    else:
        with st.spinner("Generating your birthday card"):
            try:
                response = client.responses.create(
                    model="gpt-5.6",
                    input=image_prompt,
                    tools=[{"type": "image_generation"}],
                )

                image_data = [
                    output.result
                    for output in response.output
                    if output.type == "image_generation_call"
                ]
                if not image_data:
                    st.error("Image generation failed")
                else:
                    image_base64 = image_data[0]
                    image_bytes = base64.b64decode(image_base64)

                    image = Image.open(BytesIO(image_bytes)).convert('RGB')

                    card_width, card_height = image.size

                    extra_height = 120

                    new_image = Image.new("RGB", (card_width, card_height+extra_height), (255,255,255))

                    new_image.paste(image, (0,0))

                    draw = ImageDraw.Draw(new_image)

                    try:
                        font = ImageFont.truetype(r"Poppins/Poppins-Bold.ttf", 80)

                    except OSError:
                        font = ImageFont.load_default()

                    bbox = draw.textbbox((0,0), message, font=font)

                    text_width = (bbox[2] - bbox[0])

                    text_x = (card_width - text_width)//2

                    text_y = card_height +20

                    draw.text((text_x, text_y), message, fill = (10,10,10), font = font)

                    st.image(new_image, caption="🎉 Your Birthday Card", use_container_width= True)

                    img_byte_arr = BytesIO()

                    new_image.save(img_byte_arr, format = 'PNG')

                    st.download_button(
                        "Download birthday card",
                        img_byte_arr.getvalue(),
                        file_name= 'Birthday_Card.png',
                        mime= 'image/png'

                    )


            except Exception as e:
                st.error(f"Something went wrong while generating your card: {e}")

image_prompt = st.text_input("What should the card show?", placeholder="e.g. A cute bunny with balloons in park")

message = st.text_input("Your birthday message:", placeholder="e.g. Happy Birthday!!!")

if st.button("🎂 Generate my Card"):
    if not image_prompt.strip() or not message.strip():
        st.warning("Please enter both a card message and image description")
    else:
        with st.spinner("Generating your birthday card"):
            try:
                response = client.responses.create(
                    model="gpt-5.6",
                    input=image_prompt,
                    tools=[{"type": "image_generation"}],
                )

                image_data = [
                    output.result
                    for output in response.output
                    if output.type == "image_generation_call"
                ]
                if not image_data:
                    st.error("Image generation failed")
                else:
                    image_base64 = image_data[0]
                    image_bytes = base64.b64decode(image_base64)

                    image = Image.open(BytesIO(image_bytes)).convert('RGB')

                    card_width, card_height = image.size

                    extra_height = 120

                    new_image = Image.new("RGB", (card_width, card_height+extra_height), (255,255,255))

                    new_image.paste(image, (0,0))

                    draw = ImageDraw.Draw(new_image)

                    try:
                        font = ImageFont.truetype("arial.ttf", 80)

                    except:
                        font = ImageFont.load_default()

                    bbox = draw.textbbox((0,0), message, font=font)

                    text_width = (bbox[2] - bbox[0])

                    text_x = (card_width - text_width)//2

                    text_y = card_height +20

                    draw.text((text_x, text_y), message, fill = (10,10,10), font = font)

                    st.image(new_image, caption="🎉 Your Birthday Card", use_container_width="stretch")

                    img_byte_arr = BytesIO()

                    new_image.save(img_byte_arr, format = 'PNG')

                    st.download_button(
                        "Download birthday card",
                        img_byte_arr.getvalue(),
                        file_name= 'Birthday_Card.png',
                        mime= 'image/png'

                    )


            except Exception as e:
                st.error(f"Error{e}")
