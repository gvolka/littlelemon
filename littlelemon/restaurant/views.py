from django.shortcuts import render
from rest_framework import generics, viewsets, permissions
from restaurant.models import Menu, Booking
from restaurant.serializers import MenuSerializer, BookingSerializer

def index(request):
    return render(request, 'index.html', {})

class MenuItemsView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated] 

    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class SingleMenuItemView(
    generics.RetrieveUpdateAPIView,
    generics.DestroyAPIView
):
    permission_classes = [permissions.IsAuthenticated] 
    
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class BookingViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated] 

    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    
