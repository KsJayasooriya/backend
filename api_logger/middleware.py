import time
import json
from django.utils.deprecation import MiddlewareMixin
from .models import APILog

class APILogMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.start_time = time.time()
        
        # Read request body safely
        try:
            request._body_cache = request.body
        except Exception:
            request._body_cache = b''

    def process_response(self, request, response):
        # Don't log admin requests or static/media files
        if request.path.startswith('/admin/') or request.path.startswith('/media/') or request.path.startswith('/static/'):
            return response

        execution_time = int((time.time() - getattr(request, 'start_time', time.time())) * 1000)
        
        # Extract Request Body
        req_body = getattr(request, '_body_cache', b'').decode('utf-8', errors='replace')
        
        # Extract Response Body
        res_body = ''
        if hasattr(response, 'content'):
            res_body = response.content.decode('utf-8', errors='replace')
        elif hasattr(response, 'streaming_content'):
            res_body = 'Streaming response'

        # Get IP address
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')

        # Get request headers (excluding some sensitive or large ones if needed, but saving everything for now)
        headers = {k: v for k, v in request.META.items() if k.startswith('HTTP_')}
        
        user = request.user if hasattr(request, 'user') and request.user.is_authenticated else None

        APILog.objects.create(
            user=user,
            endpoint=request.path,
            method=request.method,
            request_headers=json.dumps(headers),
            request_body=req_body,
            response_status=response.status_code,
            response_body=res_body,
            ip_address=ip,
            execution_time_ms=execution_time
        )
        
        return response

    def process_exception(self, request, exception):
        # Even if an exception occurs, process it as a 500 response
        pass

