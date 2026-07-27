from huggingface_hub import InferenceClient

from config import HF_TOKEN

from config import HF_MODEL

from utils.exceptions import AIServiceError

client = InferenceClient(api_key=HF_TOKEN)


def ask_huggingface(prompt):

    try:

        response = client.chat.completions.create(

            model=HF_MODEL,

            messages=[

                {

                    "role":"user",

                    "content":prompt

                }

            ]

        )

        return response.choices[0].message.content

    except Exception as e:

        raise AIServiceError(

            "Hugging Face",

            str(e)

        )