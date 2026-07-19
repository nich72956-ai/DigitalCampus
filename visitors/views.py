from rest_framework.permissions import IsAuthenticated

from accounts.permissions import (
    IsReceptionist,
    IsAdministrator
)
from django.utils import timezone

from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Visitor
from .serializers import VisitorSerializer



from .utils import generate_visitor_qr


class VisitorViewSet(viewsets.ModelViewSet):

    queryset = Visitor.objects.all()

    serializer_class = VisitorSerializer


    def get_permissions(self):

        if self.action in [
            "create",
            "update",
            "partial_update",
            "destroy"
        ]:

            permission_classes = [
                IsReceptionist | IsAdministrator
            ]

        else:

            permission_classes = [
                IsAuthenticated
            ]

        return [
            permission()
            for permission in permission_classes
        ]



    def perform_create(self, serializer):

        visitor = serializer.save()

        generate_visitor_qr(visitor)



@api_view(["POST"])
def visitor_check_in(request):

    visitor_id = request.data.get(
        "visitor_id"
    )


    try:

        visitor = Visitor.objects.get(
            id=visitor_id
        )

    except Visitor.DoesNotExist:

        return Response(
            {
                "error": "Visitor not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )


    visitor.status = "INSIDE"
    visitor.exit_time = None
    visitor.save()


    return Response(
        {
            "message": "Visitor checked in",
            "visitor": visitor.full_name,
            "time": visitor.entry_time
        }
    )



@api_view(["POST"])
def visitor_check_out(request):

    visitor_id = request.data.get(
        "visitor_id"
    )


    try:

        visitor = Visitor.objects.get(
            id=visitor_id
        )

    except Visitor.DoesNotExist:

        return Response(
            {
                "error": "Visitor not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )


    visitor.status = "LEFT"
    visitor.exit_time = timezone.now()
    visitor.save()


    return Response(
        {
            "message": "Visitor checked out",
            "visitor": visitor.full_name,
            "exit_time": visitor.exit_time
        }
    )
