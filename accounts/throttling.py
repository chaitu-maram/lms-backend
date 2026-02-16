from rest_framework.throttling import SimpleRateThrottle

class OTPResendThrottle(SimpleRateThrottle):
    scope = 'otp_resend'

    def get_cache_key(self, request, view):
        email = request.data.get('email')
        if not email:
            return None  # No throttle if email missing
        return self.cache_format % {
            'scope': self.scope,
            'ident': email.lower(),
        }
