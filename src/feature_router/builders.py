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


def build_virtual_service(service, namespace, branches):
    routes = []
    main_route = {"route": [{"destination": {"host": service, "subset": "main"}}]}
    for branch in branches:
        routes.append(
            {
                "match": [{"headers": {"X-Feature-Branch": {"exact": branch}}}],
                "route": [
                    {
                        "destination": {
                            "host": service,
                            "subset": branch,
                        }
                    }
                ],
            }
        )
    routes.append(main_route)
    return {
        "apiVersion": "networking.istio.io/v1",
        "kind": "VirtualService",
        "metadata": {
            "name": service,
            "namespace": namespace,
        },
        "spec": {"hosts": [service], "http": routes},
    }


def branches_for_service(items, service):
    branches = []
    for item in items:
        if service == item["spec"]["service"]:
            branches.append(item["spec"]["branch"])
    return sorted(branches)
