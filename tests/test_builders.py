from feature_router.builders import build_destination_rule


def test_dr_no_branches():
    result = build_destination_rule("demo-api", "default", [])

    assert len(result["spec"]["subsets"]) == 1
    assert result["spec"]["subsets"][0] == {
        "name": "main",
        "labels": {"feature": "main"},
    }


def test_dr_one_branch():
    result = build_destination_rule("demo-api", "default", ["feat-a"])

    assert len(result["spec"]["subsets"]) == 2
    assert result["spec"]["subsets"][1] == {
        "name": "feat-a",
        "labels": {"feature": "feat-a"},
    }


def test_dr_two_branches():
    result = build_destination_rule("demo-api", "default", ["feat-a", "feat-b"])

    assert len(result["spec"]["subsets"]) == 3
    assert result["spec"]["subsets"][1] == {
        "name": "feat-a",
        "labels": {"feature": "feat-a"},
    }
    assert result["spec"]["subsets"][2] == {
        "name": "feat-b",
        "labels": {"feature": "feat-b"},
    }
