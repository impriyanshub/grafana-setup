from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
import time
import random

@api_view(['GET'])
def hello_world(request):
    """Simple hello world endpoint"""
    return Response({'message': 'Hello World from Django!'})

@api_view(['GET'])
def health_check(request):
    """Health check endpoint"""
    # Simulate some processing time
    time.sleep(random.uniform(0.1, 0.5))
    return Response({
        'status': 'healthy',
        'timestamp': time.time()
    })

@api_view(['GET'])
def dummy_data(request):
    """Generate dummy data for testing"""
    data = {
        'users': random.randint(100, 1000),
        'requests': random.randint(1000, 10000),
        'errors': random.randint(0, 50)
    }
    return Response(data)

def home(request):
    """Simple home page"""
    return JsonResponse({'message': 'Django Monitoring App is running!'})
