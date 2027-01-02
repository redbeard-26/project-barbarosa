"""Python bridge test for ProjectBarbarosa.Module44 (1+1D Bondi boosts & causal-cone invariance).

Verifies all 10 Lean 4 theorems over 500 deterministic randomized trials.
"""

import random


def dot(p, q):
    return p[0] * q[1] + p[1] * q[0]


def diamond_area(p):
    return p[0] * p[1]


def is_null(p):
    return p[0] == 0 or p[1] == 0


def is_timelike(p):
    return (p[0] > 0 and p[1] > 0) or (p[0] < 0 and p[1] < 0)


def is_spacelike(p):
    return (p[0] > 0 and p[1] < 0) or (p[0] < 0 and p[1] > 0)


def is_future(p):
    return p[0] >= 0 and p[1] >= 0


def apply_boost(boost, p):
    a, b = boost
    return (a * a * p[0], b * b * p[1])


def compose_boost(b2, b1):
    return (b2[0] * b1[0], b2[1] * b1[1])


def main():
    rng = random.Random(20270102 + 44)
    trials = 500

    for i in range(trials):
        p = (rng.randint(-50, 50), rng.randint(-50, 50))
        q = (rng.randint(-50, 50), rng.randint(-50, 50))
        b1 = (rng.randint(1, 12), rng.randint(1, 12))
        b2 = (rng.randint(1, 12), rng.randint(1, 12))

        # 1. dot_symm
        assert dot(p, q) == dot(q, p), f"dot_symm failed at trial {i}"

        # 2. causal_trichotomy
        kinds = (is_null(p), is_timelike(p), is_spacelike(p))
        assert sum(kinds) == 1, f"causal_trichotomy failed at trial {i}: {p}"

        # 3. timelike_area_pos
        if is_timelike(p):
            assert diamond_area(p) > 0, f"timelike_area_pos failed at trial {i}"

        # 4. spacelike_area_neg
        if is_spacelike(p):
            assert diamond_area(p) < 0, f"spacelike_area_neg failed at trial {i}"

        # 5. null_iff_area_zero
        assert is_null(p) == (diamond_area(p) == 0), f"null_iff_area_zero failed at trial {i}"

        bp = apply_boost(b1, p)
        a, b = b1

        # 6. boost_area_scales
        assert diamond_area(bp) == (a * b) * (a * b) * diamond_area(p), (
            f"boost_area_scales failed at trial {i}"
        )

        # 7. boost_preserves_null
        assert is_null(bp) == is_null(p), f"boost_preserves_null failed at trial {i}"

        # 8. boost_preserves_timelike
        assert is_timelike(bp) == is_timelike(p), f"boost_preserves_timelike failed at trial {i}"

        # 9. boost_preserves_future
        assert is_future(bp) == is_future(p), f"boost_preserves_future failed at trial {i}"

        # 10. boost_composition
        lhs = apply_boost(b2, apply_boost(b1, p))
        rhs = apply_boost(compose_boost(b2, b1), p)
        assert lhs == rhs, f"boost_composition failed at trial {i}"

    print(f"PASS: Module 44 bridge test ({trials}/{trials} trials verified)")


if __name__ == "__main__":
    main()
