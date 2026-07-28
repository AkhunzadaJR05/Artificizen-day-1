import os
import types
import numpy as np
import pytest

OFFLINE_TEST_MODE = os.environ.get("OFFLINE_TEST_MODE", "0") == "1"


@pytest.fixture(autouse=True, scope="session")
def stub_external_services():
    """
    This fixture only activates when OFFLINE_TEST_MODE=1 is set. With a real
    GROQ_API_KEY and network access, the suite runs against the actual Groq
    API and downloads the real embedding model on first run — that is the
    intended way to run these tests.

    OFFLINE_TEST_MODE exists for environments with no network access to
    api.groq.com or huggingface.co. It replaces the embedding model with
    random vectors and the Groq client with a fixed-output fake, so the
    suite can still verify request/response wiring, caching, and routing
    without needing real services. It cannot verify real answer quality.
    """
    if not OFFLINE_TEST_MODE:
        yield
        return

    class FakeModel:
        def encode(self, texts):
            if isinstance(texts, str):
                texts = [texts]
            return np.random.rand(len(texts), 384)

    import sentence_transformers
    sentence_transformers.SentenceTransformer = lambda name: FakeModel()

    from app import rag_core
    rag_core.SentenceTransformer = lambda name: FakeModel()

    class FakeChoice:
        def __init__(self, content):
            self.message = types.SimpleNamespace(content=content)
            self.delta = types.SimpleNamespace(content=content)

    class FakeResponse:
        def __init__(self, content):
            self.choices = [FakeChoice(content)]

    class FakeCompletions:
        def create(self, messages, **kwargs):
            last_user_msg = messages[-1]["content"]
            if "boiling point of mercury" in last_user_msg.lower():
                return FakeResponse("I don't know")
            return FakeResponse("Career Bird is a platform built by Abdul Ahad, using Groq and Qdrant.")

    class FakeChat:
        def __init__(self):
            self.completions = FakeCompletions()

    class FakeGroq:
        def __init__(self, api_key=None):
            self.chat = FakeChat()

    import groq
    groq.Groq = FakeGroq
    rag_core.Groq = FakeGroq

    os.environ["GROQ_API_KEY"] = "fake-key-for-offline-tests"
    yield
