class BaseLLM:
    """Parent blueprint shared by all AI model providers."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.total_tokens: int = 0

    def record_usage(self, tokens: int) ->None:
        self.total_tokens += tokens


    def summary(self) -> str:
        return f"[{self.name}] Total tokens used: {self.total_tokens}"

class LocalVLLM(BaseLLM):
     """Child class for models running locally on RHEL GPU servers."""

     def __init__(self, name: str, port: int) -> None:
        super().__init__(name)
        self.port = port

     def generate(self, prompt: str) -> str:
      self.record_usage(150)
      return f"Local VLLM ({self.name} on port {self.port}) answered: {prompt}"

class CloudLLM(BaseLLM):

    """Child class for models running in the cloud APA."""

    def __init__(self, name: str, region: str) -> None:
       super().__init__(name)
       self.region = region

    def generate(self, prompt: str) -> str:
       self.record_usage(300)
       return f"Cloud API ({self.name} in {self.region}) answered: {prompt}"


if __name__ == "__main__":
    local_model = LocalVLLM(name="llama-3-8b", port=8000)
    cloud_model = CloudLLM(name="gemini-2.5-pro", region="us-central1")

    print(local_model.generate("Check systemd status"))
    print(cloud_model.generate("Summarize incident report"))

    print("\n--- Inherited Parent Summaries ---")
    print(local_model.summary())
    print(cloud_model.summary())


