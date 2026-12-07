import kopf


@kopf.on.create("routing.example.com", "v1", "featurebranches")
def on_create(spec, name, namespace, logger, patch, **kwargs):
    service = spec["service"]
    branch = spec["branch"]
    logger.info(f"FeatureBranch {namespace}/{name}: service={service}, branch={branch}")
    patch.status["phase"] = "Seen"
