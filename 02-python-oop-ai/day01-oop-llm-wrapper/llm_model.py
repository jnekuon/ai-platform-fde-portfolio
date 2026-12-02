class LLMModel:
    """Blueprint representing an AI language model endpoint."""

    def __init__(self, name: str, provider: str, cost_per_1k_tokens: float) -> None:
        self.name = name
        self.provider = provider
        self.cost_per_1k_tokens = cost_per_1k_tokens
        self.total_tokens_used: int = 0
        self.request_count: int = 0

    def run_inference(self, prompt: str, estimated_tokens: int) -> str:
        """Simulate running a prompt and update usage metrics."""
        self.total_tokens_used += estimated_tokens
        self.request_count += 1
        return f"[{self.provider} | {self.name}] Processed prompt ({len(prompt)} chars, {estimated_tokens} tokens)"

    def calculate_total_cost(self) -> float:
        """Calculate cumulative cost in USD based on tokens consumed."""
        return round((self.total_tokens_used / 1000) * self.cost_per_1k_tokens, 6)

    def summary(self) -> str:
        """Return a formatted status summary of this model instance."""
        return (
            f"Model: {self.name} ({self.provider}) | "
            f"Requests: {self.request_count} | "
            f"Tokens: {self.total_tokens_used} | "
            f"Total Cost: ${self.calculate_total_cost():.6f}"
        )


if __name__ == "__main__":
    # Instantiate two distinct model objects from the same blueprint
    local_llama = LLMModel(name="llama-3-8b", provider="vLLM-Local", cost_per_1k_tokens=0.0002)
    cloud_model = LLMModel(name="gemini-2.5-pro", provider="Vertex-AI", cost_per_1k_tokens=0.0035)

    # Simulate inference calls
    print(local_llama.run_inference("Summarize RHEL SELinux logs", estimated_tokens=450))
    print(local_llama.run_inference("Check firewalld rich rules", estimated_tokens=300))
    print(cloud_model.run_inference("Design multi-region Kubernetes architecture", estimated_tokens=1200))

    print("\n--- Usage Summaries ---")
    print(local_llama.summary())
    print(cloud_model.summary())
