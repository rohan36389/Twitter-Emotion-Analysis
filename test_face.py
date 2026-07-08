import urllib.request
import image_emotion
import os

url = "https://upload.wikimedia.org/wikipedia/en/7/7d/Lenna_%28test_image%29.png"
img_path = "test_face.png"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req) as response, open(img_path, "wb") as out_file:
    out_file.write(response.read())

print("Testing face analysis...")
res = image_emotion.analyze_face_emotion(img_path)
print("Result:", res)

if os.path.exists(img_path):
    os.remove(img_path)
