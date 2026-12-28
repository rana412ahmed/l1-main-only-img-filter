import streamlit as st
from PIL import Image, ImageFilter
import numpy as np
import io


# 1. Vintage Filter
def filter_vintage(img):
    arr = np.array(img, dtype=np.float32)

    arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.1 + 20, 0, 255)
    arr[:, :, 1] = np.clip(arr[:, :, 1] * 0.9 + 10, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.75, 0, 255)

    return Image.fromarray(arr.astype(np.uint8))


# 2. Black & White Filter
def filter_bw(img):
    return img.convert("L").convert("RGB")


# 3. Cinema Filter
def filter_cinema(img):
    arr = np.array(img, dtype=np.float32)

    arr[:, :, 0] = np.clip(arr[:, :, 0] * 0.9, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] * 1.15, 0, 255)

    # Add black cinematic bars
    bar = int(arr.shape[0] * 0.08)

    arr[:bar, :, :] = 0
    arr[-bar:, :, :] = 0

    return Image.fromarray(arr.astype(np.uint8))


# 4. Warm Filter
def filter_warm(img):
    arr = np.array(img, dtype=np.float32)

    arr[:, :, 0] = np.clip(arr[:, :, 0] + 40, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] - 40, 0, 255)

    return Image.fromarray(arr.astype(np.uint8))


# 5. Sharp Filter
def filter_sharp(img):
    return img.filter(ImageFilter.SHARPEN)


# Available Filters
FILTERS = {
    "بدون فلتر": None,
    "Vintage": filter_vintage,
    "أبيض وأسود": filter_bw,
    "Cinema": filter_cinema,
    "دافئ": filter_warm,
    "حاد": filter_sharp,
}


# Streamlit Interface
st.title("Image Filters")

uploaded_file = st.file_uploader(
    "اختر صورة",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    img = Image.open(uploaded_file).convert("RGB")

    st.subheader("Original Image")
    st.image(img)

    st.subheader("Choose a Filter")

    choice = st.radio(
        "Filter",
        list(FILTERS.keys()),
        horizontal=True
    )

    filtered = img.copy()

    if FILTERS[choice] is not None:
        filtered = FILTERS[choice](filtered)

    st.subheader("Result Image")
    st.image(filtered)

    # Download Image
    buf = io.BytesIO()
    filtered.save(buf, format="PNG")
    buf.seek(0)

    st.download_button(
        "تحميل الصورة",
        buf,
        file_name="filtered_image.png",
        mime="image/png"
    )
