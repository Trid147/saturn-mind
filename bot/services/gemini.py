import itertools
from bot.config import settings
from google import genai
from google.genai import types
from google.genai.errors import APIError

class GeminiService():
    def __init__(self) -> None:
        self.api_keys = settings.GEMINI_API_KEYS
        self.model_name = settings.DEFAULT_MODEL
        self.base_url = settings.GEMINI_BASE_URL
        self._key_cycle = itertools.cycle(self.api_keys)

    async def generate_answer(self, prompt: str, system_instruction: str, image_bytes: bytes | None = None) -> str:
        for _ in range(len(self.api_keys)):
            current_key = next(self._key_cycle)
            try:
                https_options = types.HttpOptions(base_url=self.base_url) if self.base_url else None

                client = genai.Client(api_key=current_key, http_options=https_options)

                contents: list[str | types.Part] = [prompt]
                if image_bytes:
                    contents.append(types.Part.from_bytes(data=image_bytes, mime_type='image/jpeg'))

                response = await client.aio.models.generate_content(model=self.model_name, contents=contents, #type: ignore
                 config=types.GenerateContentConfig(system_instruction=system_instruction, temperature=0.7))
                return response.text or 'Пустой ответ'
            except APIError as e:
                if e.code == 429:
                    continue
                raise
        raise RuntimeError('Every API key is outdated.')

gemini_service = GeminiService()