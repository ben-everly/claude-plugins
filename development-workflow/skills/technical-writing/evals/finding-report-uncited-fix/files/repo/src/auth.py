from functools import wraps

from flask import abort, g, request

from sessions import load_user


def require_login(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        user = load_user(request.cookies.get("session"))
        if user is None:
            abort(401)
        g.user = user
        return view(*args, **kwargs)

    return wrapped
