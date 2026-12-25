import os
import certifi
os.environ["SSL_CERT_FILE"] = certifi.where()
import requests
import time
import azure.cognitiveservices.speech as speechsdk

class AzureClient:
    def __init__(self):
        self.__api_key: str = self.__get_api_key()
        self.__endpoint: str = self.__get_api_endpoint()
        self.__region: str = self.__get_region()

    def __input_key(self, location: str) -> None:
        with open(location, "w", encoding="utf-8") as file:
            key: str = ""
            while not key:
                key = input("Enter your API Key: ")
                if not key:
                    print("API key value cannot be empty.")
            file.write(key)
        file.close()

    def __get_api_key(self) -> str:
        location: str = "Azure_tts_key.txt"
        key: str = "" 
        while not key.strip():
            if os.path.exists(location):
                key = open(location, "r", encoding="utf-8").read()
            else:
                self.__input_key(location)
        return key.strip()

    def __input_endpoint(self, location: str) -> None:
        with open(location, "w", encoding="utf-8") as file:
            endpoint: str = ""
            while not endpoint:
                endpoint = input("Enter your Endpoint: ")
                if not endpoint:
                    print("Endpoint value cannot be empty.")
            file.write(endpoint)
        file.close()

    def __get_api_endpoint(self) -> str:
        location: str = "Azure_tts_endpoint.txt"
        endpoint: str = ""
        while not endpoint.strip():
            if os.path.exists(location):
                endpoint = open(location, "r", encoding="utf-8").read()
            else:
                self.__input_endpoint(location)
        return endpoint.strip()

    def __input_region(self, location: str) -> None:
        with open(location, "w", encoding="utf-8") as file:
            region: str = ""
            while not region:
                region =  open(location, "r", encoding="utf-8").read()
                if not region:
                    print("Region value cannot be empty.")
            file.write(region)
        file.close()

    def __get_region(self) -> str:
        location: str = "Azure_tts_region.txt"
        region: str = ""
        while not region.strip():
            if os.path.exists(location):
                region = open(location, "r", encoding="utf-8").read()
            else:
                self.__input_region(location)
        return region.strip()

    def __test_client(self, client: speechsdk.SpeechConfig) -> bool:
        try:
            client.speech_synthesis_voice_name = "zh-TW-HsiaoChenNeural"
            synthesizer = speechsdk.SpeechSynthesizer(
                speech_config=client,
                audio_config=None,
            )
            result  = synthesizer.speak_text_async("好").get
            if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
                return True, "Connection successful"

            elif result.reason == speechsdk.ResultReason.Canceled:
                details = result.cancellation_details
                return False, details.error_details or str(details.reason)
        except Exception as e:
            return False, str(e)
    def get_client(self) -> speechsdk.SpeechConfig:
        valid: bool = False
        client: speechsdk.SpeechConfig = None
        while not valid:
            client = speechsdk.SpeechConfig(
                subscription=self.__api_key,
                region=self.__region,
            )
            valid = self.__test_client(client)
            if not valid:
                new_key: str = self.__get_api_key()
                new_endpoint: str = self.__get_api_endpoint()
                new_region: str = self.__get_region()
                self.__api_key = new_key
                self.__region = new_region
        return client

class QwenClient:
    def __init__(self):
        self.__ENDPOINT_URL: str = self.__get_api_endpoint()
        self.__HF_TOKEN: str = self.__get_hf_token()
        self.__ENDPOINT_MODEL: str = "Qwen/Qwen3-1.7B"
        self.__REQUEST_TIMEOUT: int = 300
        self.__MAX_RETRIES: int = 8
        self.__RETRY_DELAY: int = 15
        self.__CHAT_COMPLETIONS_URL: str = f"{self.__ENDPOINT_URL}/v1/chat/completions"

    def __input_endpoint(self, location: str) -> None:
        with open(location, "w", encoding="utf-8") as file:
            endpoint: str = ""
            while not endpoint:
                endpoint = input("Enter your Endpoint: ")
                if not endpoint:
                    print("Endpoint value cannot be empty.")
            file.write(endpoint)
        file.close()

    def __get_api_endpoint(self) -> str:
        location: str = "Qwen_endpoint.txt"
        endpoint: str = ""
        while not endpoint.strip():
            if os.path.exists(location):
                endpoint = open(location, "r", encoding="utf-8").read()
            else:
                self.__input_endpoint(location)
        return endpoint.strip()

    def __input_hf_token(self, location: str) -> None:
        with open(location, "w", encoding="utf-8") as file:
            hf_token: str = ""
            while not hf_token:
                hf_token = input("Enter your HF Token: ")
                if not hf_token:
                    print("HF Token cannot be empty.")
            file.write(hf_token)
        file.close()

    def __get_hf_token(self) -> str:
        location: str = "Qwen_HF_token.txt"
        hf_token: str = ""
        while not hf_token.strip():
            if os.path.exists(location):
                hf_token = open(location, "r", encoding="utf-8").read()
            else:
                self.__input_hf_token()
        return hf_token.strip()

    def __init_session(self) -> requests.Session:
        session = requests.Session()
        session.headers.update({
            "Authorization": f"Bearer {self.__HF_TOKEN}",
            "Content-Type": "application/json",
            "X-Scale-Up-Timeout": "600",
            "Accept": "application/json", 
        })
        return session

    def send_chat_request(
            self,
            system_prompt: str,
            user_prompt: str,
            temperature: float = 0,
            max_tokens: int = 4096,
    ) -> str:
        session: requests.Session = self.__init_session()
        payload: dict = {
            "model": self.__ENDPOINT_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt,

                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False,            
        }
        for attempt in range(self.__MAX_RETRIES):
            response = session.post(
                self.__CHAT_COMPLETIONS_URL,
                json=payload,
                timeout=self.__REQUEST_TIMEOUT,                
            )
            if response.status_code == 503:
                print("Hugging Face 503 response:")
                print(response.text)                
                if attempt < self.__MAX_RETRIES - 1:
                    time.sleep(self.__RETRY_DELAY)

                    continue
            response.raise_for_status()
            result: dict = response.json()
            try:
                content: str = (
                    result["choices"][0]["message"]["content"].strip()
                )
            except (KeyError, IndexError, TypeError) as error:
                raise ValueError(
                    f"Unexpected response format from Qwen: {result}"
                ) from error
            if not content:
                raise ValueError("Qwen returned an empty response.")
            return content
        raise RuntimeError(
            "The Hugging Face endpoint did not become available "
            f"after {self.__MAX_RETRIES} attempts."
        )