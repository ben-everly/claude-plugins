def tenants():
    return []


def snapshot():
    """Queue depths and request counts per tenant, keyed by tenant name."""
    return {"queues": {}, "requests_by_tenant": {}}
