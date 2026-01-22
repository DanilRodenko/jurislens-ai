import streamlit as st
from groq import Groq


class AIProvider:
    def __init__(self):
        if "GROQ_API_KEY" not in st.secrets:
            st.error("Critical Error: GROQ_API_KEY not found")
            st.stop()

        self.client = Groq(api_key=st.secrets["GROQ_API_KEY"])


        self.text_model = "llama-3.3-70b-versatile"
        self.vision_model = "meta-llama/llama-4-scout-17b-16e-instruct"

    def analyze(self, prompt, content, is_vision=False):

        try:
            if is_vision:

                response = self.client.chat.completions.create(
                    model=self.vision_model,
                    messages=[{
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:image/jpeg;base64,{content}"}
                            }
                        ]
                    }]
                )
            else:
                response = self.client.chat.completions.create(
                    model=self.text_model,
                    messages=[
                        {"role": "system", "content": prompt},
                        {"role": "user", "content": content}
                    ],
                    temperature=0.1
                )

            return response.choices[0].message.content

        except Exception as e:

            error_msg = str(e)
            if "rate_limit_exceeded" in error_msg:
                return "⚠️ Too many response. Wait one minute and refresh page."
            return f"❌ AI Error: {error_msg}"