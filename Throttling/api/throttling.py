from rest_framework.throttling import UserRateThrottle

class JackRatethrottle(UserRateThrottle):
    scope = 'jack'