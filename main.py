import os

from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
	raise SystemExit("YO API KEY AINT FOUND CUH, CHECK YO .ENV FILE")
input_url = input(
	"Enter your shorts URL: "
)  ## example: https://frenchmanwantstopay.com
print("Your GOD DAMN url: ", {input_url})
