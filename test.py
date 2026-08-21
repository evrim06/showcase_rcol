from dotenv import load_dotenv
import os
import pandas as pd
from rcol.instruments import fal, ehi, bdi_ii
from redcap import Project


# Load token from the .env file
load_dotenv()
api_token = os.getenv("RC_API_KEY")

api_url = "https://redcapdev.uol.de/api/" 

# Use individual instruments
print(f"FAL has {len(fal)} fields")
print(f"EHI has {len(ehi)} fields")
print(f"BDI-II has {len(bdi_ii)} fields")

# Stack multiple instruments for REDCap upload
all_instruments = pd.concat([fal, ehi, bdi_ii], ignore_index=True)
print(f"Combined: {len(all_instruments)} total fields")

# Upload to REDCap (requires PyCap and API credentials)

project = Project(api_url, api_token)
print(f"Connected to:",project.export_project_info()["project_title"])

project.import_metadata(all_instruments, import_format='df')
print(f"Upload done")

meta = project.export_metadata(format_type="df")
print("Forms now in the project")