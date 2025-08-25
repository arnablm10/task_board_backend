def set_refresh_token_cookie(response, refresh_token):
    response.set_cookie(
        key='refresh',
        value=str(refresh_token),
        httponly=True,
        secure=True,      # HTTPS only
        samesite='Lax', # or 'strict' for same site usage
        path='/'
    )