"""A detection formula that holds on a flat background and fails beside an edge. Needs only numpy.

    python ideal_reader.py

A computer reader slides a lesion-shaped template over noisy images and calls "lesion" when the highest response
passes a threshold, set so that 10% of healthy images are called wrongly. The formula predicts how often it finds a
lesion, assuming a flat background.
"""

from statistics import NormalDist

import numpy as np

SIZE, TRIALS, FALSE_ALARMS = 48, 1500, 0.10
SEARCH_SHARE = 0.7  # independent places per pixel searched: neighbouring places overlap. Fitted, so check it yourself
N = NormalDist()


def disc(centre, radius, size=SIZE, sub=5):
    """Share of each pixel that a disc fills."""
    x = (np.arange(size * sub) + 0.5) / sub - 0.5
    inside = (x[:, None] - centre[0]) ** 2 + (x[None, :] - centre[1]) ** 2 <= radius**2
    return inside.reshape(size, sub, size, sub).mean(axis=(1, 3))


def formula(d):
    """Chance of finding a lesion that stands `d` noise units out, anywhere in the image."""
    healthy = 1 - FALSE_ALARMS
    threshold = N.inv_cdf(healthy ** (1 / (SEARCH_SHARE * SIZE**2)))
    return 1 - N.cdf(threshold - d) * healthy


def reader(background, lesion, template, rng):
    """Found and false alarm rates of the computer reader, over noisy copies of the two images."""
    shape = np.conj(np.fft.fft2(np.fft.ifftshift(template)))

    def highest(image):
        found = []
        for _ in range(TRIALS):
            noisy = image + rng.normal(size=image.shape)
            found.append(np.fft.ifft2(np.fft.fft2(noisy) * shape).real.max())
        return np.array(found)

    threshold = np.quantile(highest(background), 1 - FALSE_ALARMS)  # set on one set of healthy images
    return (highest(background + lesion) > threshold).mean(), (highest(background) > threshold).mean()


def main():
    rng = np.random.default_rng(0)
    middle = SIZE // 2
    template = disc((middle, middle), 1.6)
    around = disc((middle, middle), 4) > 0
    template = np.where(around, template - template[around].mean(), 0)  # so that a flat background gives nothing
    template /= np.sqrt((template**2).sum())

    flat = np.zeros((SIZE, SIZE))
    edge = flat.copy()
    edge[:, middle + 4 :] = 6.0  # a bright region, such as fluid, a few pixels from the lesion

    print("contrast   formula   flat background   beside a bright edge")
    rows = []
    for contrast in (1.4, 1.8, 2.2):
        lesion = contrast * disc((middle, middle), 1.6)
        predicted = formula(float((lesion * template).sum()))
        on_flat, false_flat = reader(flat, lesion, template, rng)
        on_edge, false_edge = reader(edge, lesion, template, rng)
        rows.append((predicted, on_flat, on_edge))
        print(f"{contrast:8.1f} {predicted:9.0%} {on_flat:17.0%} {on_edge:22.0%}")
        assert abs(false_flat - FALSE_ALARMS) < 0.05 and abs(false_edge - FALSE_ALARMS) < 0.05
    print("False alarms are near 10% in every case, so the rates can be compared.")
    assert all(abs(p - f) < 0.10 for p, f, _ in rows), "the formula should hold on a flat background"
    assert any(p - e > 0.30 for p, _, e in rows), "and be far too hopeful beside an edge"


if __name__ == "__main__":
    main()
