from dotenv import load_dotenv
load_dotenv()

import os
print("API KEY:", os.getenv("PERPLEXITY_API_KEY"))
