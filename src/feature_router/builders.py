def build_destination_rule(service, namespace, branches):
    subsets = [{"name": "main", "labels": {"feature": "main"}}]
    for branch in branches:
        subsets.append({"name": branch, "labels": {"feature": branch}})
    return {
        "apiVersion": "networking.istio.io/v1",
        "kind": "DestinationRule",
        "metadata": {
            "name": service,
            "namespace": namespace,
        },
        "spec": {
            "host": service,
            "subsets": subsets,
        },
    }
