from django.http import HttpResponse
from django.utils.deprecation import MiddlewareMixin    

class MiddlewareExceptionHandler(MiddlewareMixin):

#     def __init__(self, get_response):
#         self.get_response = get_response
#         print("Middleware Initialized")

#     def __call__(self, request):
#         print("Middleware Call - Before View")
#         response = self.get_response(request)

       
    def process_request(self, request):
        print("Request Came to Middleware:", request.path)

        user_agent = request.META.get('HTTP_USER_AGENT', '')
        print("User Agent:", user_agent)

        remote_address = request.META.get('REMOTE_ADDR', 'Unknown')
        print("Remote Address:", remote_address)

        request_method = request.method
        print("Request Method:", request_method)

        request_path = request.get_full_path()
        print("Request Path:", request_path)

    def process_response(self, request, response):
        print("Response from Middleware:", response.status_code)
        return response

    def process_exception(self, request, exception):
        print("Exception Caught in Middleware:", str(exception))
        return HttpResponse(
            "An error occurred: {}".format(str(exception)),
            status=500
        )    
