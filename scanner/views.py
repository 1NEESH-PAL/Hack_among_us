from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.files.storage import default_storage
from datetime import datetime
import os

def get_next_scan_number():
    scan_dir = 'media/scans/'
    if not os.path.exists(scan_dir):
        os.makedirs(scan_dir)
    existing = os.listdir(scan_dir)
    return len(existing) + 1

@api_view(['POST'])
def scan(request):
    if 'audio_file' not in request.FILES:
        return Response({'error': 'No audio file received'}, status=400)

    audio_file = request.FILES['audio_file']
    
    scan_number = get_next_scan_number()
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    filename = f'scan_{scan_number:03d}_{timestamp}.wav'
    
    file_path = default_storage.save(f'scans/{filename}', audio_file)

    return Response({
        'status': 'success',
        'message': f'Scan #{scan_number:03d} saved!',
        'file': filename
    })
