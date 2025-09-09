import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL:").strip()


      # Directory for saving images 
      save_dir = "fetched_images"
      os.makedirs(save_dir, exist_ok=True)
    try:
        # Try fetching the image
        response = requests.get(url,
stream=True, timeout=10)
        response.raise_for_status() # Raise error for bad status codes

        # Try extracting filename from URL
        parsed_url =urlparse(url)
        filename =
os.path.basement(parsed_url.path)

       # if no filename in URL, generate one 
       if not filename:
           filename =
f"image_{uuid4().hex}".jpg"

     #Full save path
     filepath = os.path.join(save_dir , 
filename)
          # Save image in binary mode
          with open(filepath, "wb") as file:
                 for chunk in 
response.iter_contet(1024):
             file.write(chunk)

       print(f"image successfully saved
             to: { filepath}")
       except
requests.exceptions.requestsException as e:
         print(f" failed to fetch the image.reason: {e}")

         if __name__=="__main__":
         fetch_image()

