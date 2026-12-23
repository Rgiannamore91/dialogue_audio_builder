import os
import certifi
os.environ["SSL_CERT_FILE"] = certifi.where()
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
                endpoint = input("Enter your Endpoint Key: ")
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