from feature_router.builders import build_destination_rule, build_virtual_service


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


def test_vs_no_branches():
    result = build_virtual_service("demo-api", "default", [])

    assert len(result["spec"]["http"]) == 1
    assert result["spec"]["http"][0] == {
        "route": [{"destination": {"host": "demo-api", "subset": "main"}}]
    }


def test_vs_one_branch():
    result = build_virtual_service("demo-api", "default", ["feat-a"])

    assert len(result["spec"]["http"]) == 2
    assert result["spec"]["http"][0] == {
        "match": [{"headers": {"X-Feature-Branch": {"exact": "feat-a"}}}],
        "route": [
            {
                "destination": {
                    "host": "demo-api",
                    "subset": "feat-a",
                }
            }
        ],
    }
    assert result["spec"]["http"][-1] == {
        "route": [
            {
                "destination": {
                    "host": "demo-api",
                    "subset": "main",
                }
            }
        ],
    }


def test_vs_two_branches():
    result = build_virtual_service("demo-api", "default", ["feat-a", "feat-b"])

    assert result["spec"]["hosts"] == ["demo-api"]
    assert len(result["spec"]["http"]) == 3
    assert result["spec"]["http"][0] == {
        "match": [{"headers": {"X-Feature-Branch": {"exact": "feat-a"}}}],
        "route": [
            {
                "destination": {
                    "host": "demo-api",
                    "subset": "feat-a",
                }
            }
        ],
    }
    assert result["spec"]["http"][1] == {
        "match": [{"headers": {"X-Feature-Branch": {"exact": "feat-b"}}}],
        "route": [
            {
                "destination": {
                    "host": "demo-api",
                    "subset": "feat-b",
                }
            }
        ],
    }
    assert result["spec"]["http"][-1] == {
        "route": [
            {
                "destination": {
                    "host": "demo-api",
                    "subset": "main",
                }
            }
        ],
    }
