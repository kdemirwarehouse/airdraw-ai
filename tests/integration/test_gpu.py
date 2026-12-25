"""Check the CUDA build of PyTorch. Skipped on machines without torch or a GPU."""

import pytest

torch = pytest.importorskip("torch", reason="train extra not installed")


@pytest.mark.skipif(not torch.cuda.is_available(), reason="no CUDA device")
def test_gru_mixed_precision_step_on_gpu() -> None:
    model = torch.nn.GRU(3, 32, batch_first=True).cuda()
    inputs = torch.randn(4, 16, 3, device="cuda")
    with torch.autocast("cuda"):
        output, _ = model(inputs)
    output.float().square().mean().backward()

    assert all(torch.isfinite(p.grad).all() for p in model.parameters())
