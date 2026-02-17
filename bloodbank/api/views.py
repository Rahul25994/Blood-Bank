from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from donors.models import Donor
from .serializers import DonorSerializer
from rest_framework.permissions import IsAdminUser
from blood_requests.models import BloodRequest

@api_view(['GET'])
def donor_list(request):
    donors = Donor.objects.all()
    serializer = DonorSerializer(donors, many=True)
    return Response(serializer.data)




@api_view(['GET'])
@permission_classes([IsAdminUser])
def api_pending_requests(request):
    data = list(
        BloodRequest.objects
        .filter(status='Pending')
        .values()
    )
    return Response(data)


@api_view(['POST'])
@permission_classes([IsAdminUser])
def api_update_status(request, id):
    req = BloodRequest.objects.get(id=id)
    req.status = request.data.get('status')
    req.save()
    return Response({'message': 'Status updated'})
