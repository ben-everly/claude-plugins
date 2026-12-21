from functools import wraps

from flask import abort, request


def require_auth(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not request.headers.get("Authorization"):
            abort(401)
        return view(*args, **kwargs)

    return wrapped
