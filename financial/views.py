from django.db import models
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from .models import MonthlyFee
from .serializers import MonthlyFeeSerializer

class MonthlyFeeViewSet(viewsets.ModelViewSet):
    queryset = MonthlyFee.objects.all()
    serializer_class = MonthlyFeeSerializer

    @action(detail=False, methods=['get'])
    def summary(self, request):
        from django.db.models import Sum
        
        totals = MonthlyFee.objects.aggregate(
            total=Sum('value'),
            pago=Sum('value', filter=models.Q(status='pago')),
            pendente=Sum('value', filter=models.Q(status='pendente')),
            atrasado=Sum('value', filter=models.Q(status='atrasado'))
        )
        
        return Response({
            'total': float(totals['total'] or 0),
            'pago': float(totals['pago'] or 0),
            'pendente': float(totals['pendente'] or 0),
            'atrasado': float(totals['atrasado'] or 0)
        })

    @action(detail=True, methods=['post'], parser_classes=[MultiPartParser, FormParser], url_path='upload-proof')
    def upload_proof(self, request, pk=None):
        fee = self.get_object()
        file = request.data.get('proof_of_payment')
        
        if not file:
            return Response({'error': 'No file provided'}, status=status.HTTP_400_BAD_REQUEST)

        fee.proof_of_payment = file
        fee.status = 'pago' # Auto-update status on upload (simplification)
        fee.save()
        
        serializer = self.get_serializer(fee)
        return Response(serializer.data)
