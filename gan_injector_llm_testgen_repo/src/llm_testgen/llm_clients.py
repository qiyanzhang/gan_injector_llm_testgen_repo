from __future__ import annotations

from dataclasses import dataclass


class LLMClient:
    """Minimal interface for any LLM provider."""

    def generate(self, prompt: str, *, unit_id: str | None = None) -> str:
        raise NotImplementedError


@dataclass
class MockLLMClient(LLMClient):
    """Deterministic offline generator for course reproducibility.

    It does not call any API. It returns pytest code according to the focal unit id.
    Replace this class with an actual LLM client when needed.
    """

    def generate(self, prompt: str, *, unit_id: str | None = None) -> str:
        uid = unit_id or ""
        if "generator" in uid:
            return GENERATOR_TEST
        if "discriminator" in uid:
            return DISCRIMINATOR_TEST
        if "inject" in uid:
            return INJECTOR_TEST
        if "config" in uid:
            return CONFIG_TEST
        return GENERIC_TEST


GENERATOR_TEST = '''import torch

from gan_injector.models.generator import Generator


def test_generator_forward_shape_dtype_and_finite():
    torch.manual_seed(0)
    batch_size = 4
    latent_dim = 16
    output_dim = 32
    model = Generator(latent_dim=latent_dim, output_dim=output_dim)
    z = torch.randn(batch_size, latent_dim)

    out = model(z)

    assert isinstance(out, torch.Tensor)
    assert out.shape == (batch_size, output_dim)
    assert out.dtype == torch.float32
    assert torch.isfinite(out).all()
'''

DISCRIMINATOR_TEST = '''import torch

from gan_injector.models.discriminator import Discriminator


def test_discriminator_forward_preserves_batch_and_is_finite():
    torch.manual_seed(0)
    batch_size = 3
    input_dim = 32
    model = Discriminator(input_dim=input_dim)
    x = torch.randn(batch_size, input_dim)

    score = model(x)

    assert isinstance(score, torch.Tensor)
    assert score.shape == (batch_size, 1)
    assert score.dtype == torch.float32
    assert torch.isfinite(score).all()
'''

INJECTOR_TEST = '''import pytest
import torch

from gan_injector.injector import inject_trigger


def test_inject_trigger_preserves_shape_dtype_and_epsilon_bound():
    x = torch.zeros(2, 3, 8, 8, dtype=torch.float32)
    epsilon = 0.25

    injected = inject_trigger(x, trigger_value=1.0, epsilon=epsilon)

    assert isinstance(injected, torch.Tensor)
    assert injected.shape == x.shape
    assert injected.dtype == x.dtype
    assert torch.isfinite(injected).all()
    assert torch.max(torch.abs(injected - x)) <= epsilon + 1e-6


def test_inject_trigger_rejects_negative_epsilon():
    x = torch.zeros(1, 3, 4, 4)
    with pytest.raises(ValueError):
        inject_trigger(x, trigger_value=1.0, epsilon=-0.1)
'''

CONFIG_TEST = '''from types import SimpleNamespace

from gan_injector.utils.config import build_config


def test_build_config_with_minimal_args():
    args = SimpleNamespace(lr=0.001, batch_size=8, epochs=1, device="cpu")

    config = build_config(args)

    assert config.lr == 0.001
    assert config.batch_size == 8
    assert config.epochs == 1
    assert config.device == "cpu"


def test_build_config_sets_default_device_cpu():
    args = {"lr": 0.01, "batch_size": 4, "epochs": 2}

    config = build_config(args)

    assert config.device == "cpu"
'''

GENERIC_TEST = '''def test_placeholder():
    assert True
'''


def get_client(provider: str) -> LLMClient:
    if provider == "mock":
        return MockLLMClient()
    raise ValueError(
        f"Unsupported provider: {provider}. Add your client in llm_clients.py or use --provider mock."
    )
