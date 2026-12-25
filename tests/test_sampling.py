"""pixels.sampling = "regular": the same square grid of rays in every pixel."""
import numpy as np
import pytest

from test_intensity_noise import TOML, pig


def rays(tmp, rpp, extra):
    p = tmp / "c.toml"
    p.write_text(TOML.format(out=tmp, seed=1, rpp=rpp, extra=extra))
    cfg = pig.load_config(p)
    return pig._generate_pixelated_rays(cfg, pig._build_mask(cfg), np.random.default_rng(1))


def test_regular_grid(tmp_path):
    _, _, energy, uv = rays(tmp_path, 4, 'sampling = "regular"')
    uv = uv.reshape(-1, 4, 2)
    np.testing.assert_allclose(uv - uv.mean(1, keepdims=True), [[[-0.25, -0.25], [0.25, -0.25], [-0.25, 0.25], [0.25, 0.25]]] * len(uv), atol=1e-12)
    np.testing.assert_allclose(energy, 10.0 / 4)


def test_needs_a_square_number(tmp_path):
    with pytest.raises(ValueError, match="square number"):
        rays(tmp_path, 8, 'sampling = "regular"')
