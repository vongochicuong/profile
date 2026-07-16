import base64
import os

# Save the original image as base64 to embed it directly in the HTML file.
# Note: The images are passed in the conversation context. Let's find them or simulate a beautiful UI with CSS or local files if we have the file paths. 
# Since I need to generate an index.html file with data embedded, let's look at the input files if any. 
# The user attached three images: 1 avatar, 1 zalo icon, 1 facebook icon.
# Let's see if there are files in the working directory.

print(os.listdir('.'))