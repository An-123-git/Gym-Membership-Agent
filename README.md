# Gym Membership AI
Upload the contents of this folder to a GitHub repository, including the images and .streamlit folder. On https://share.streamlit.io choose the repository and app.py as the entry point. In Advanced settings > Secrets add:
```toml
GYM_WEBHOOK_URL = "https://YOUR-N8N-HOST/webhook/YOUR-PATH"
```
Use the active production webhook, not the test URL. Do not commit secrets. The endpoint must accept POST JSON with age (years), height (cm), weight (kg), activity, goal, food_preference and message. It should return JSON with output or response, or plain text. If your existing workflow uses different keys, adapt the payload in app.py. Configure authentication/rate limits on the backend before public launch. No teen profile is sent to the backend. Adult profile transmission requires consent. Review the backend privacy and retention policy before launch.
Local: pip install -r requirements.txt; streamlit run app.py
The included images are original programmatic graphic placeholders, not the official brand logo. Replace them as desired.
